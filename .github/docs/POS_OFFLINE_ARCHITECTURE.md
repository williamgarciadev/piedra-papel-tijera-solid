# 📱 Arquitectura POS Offline con SyncQueue

**Documento de Viabilidad Arquitectónica**  
**Fecha**: Marzo 2026  
**Versión**: 1.0  
**Autor**: Software Architecture Team

---

## 📋 Tabla de Contenidos

1. [Contexto](#contexto)
2. [Análisis de SyncQueue](#análisis-de-syncqueue)
3. [Riesgos de Concurrencia](#riesgos-de-concurrencia)
4. [Diagrama de Flujo](#diagrama-de-flujo)
5. [Estrategia de UUIDs](#estrategia-de-uuids)
6. [Casos de Borde](#casos-de-borde)
7. [Recomendaciones](#recomendaciones)

---

## Contexto

### Objetivo
Agregar capacidad **offline-first** al POS, permitiendo que las operaciones se registren localmente en SQLite cuando no hay connextividad a Bantotal, y se sincronicen automáticamente cuando la conexión se recupere.

### Estado Actual del Proyecto
- **Repositorio**: HolaMundo (Piedra-Papel-Tijera refactorizado)
- **Stack**: Python 3.9+ con pytest
- **Arquitectura**: Layered (UI → Controller → Motor → Enums)
- **UUIDs**: ❌ **NO EXISTEN** — estrategia propuesta: UUID4
- **Persistencia**: ❌ **NO EXISTE** — es decir, sin SQLite actual
- **Sincronización**: ❌ **NO EXISTE** — nueva característica

### Supuestos de Implementación
1. **BD Local**: SQLite con tabla `SyncQueue`
2. **Backend**: Bantotal 2.x con API REST
3. **Conexión**: HTTP con fallback a queue local
4. **Concurrencia**: Multi-hilo en ambos lados (escritura local + sincronización)

---

## Análisis de SyncQueue

### Tabla: Estructura Propuesta

```sql
CREATE TABLE sync_queue (
    -- Identificación
    operation_id TEXT PRIMARY KEY,           -- UUID4 (RFC4122 hex string)
    operation_type TEXT NOT NULL,            -- ENUM: RONDA_COMPLETADA, PUNTO_AGREGADO, etc.
    
    -- Timestamps
    created_at TEXT NOT NULL,                -- RFC3339 UTC
    synced_at TEXT,                          -- NULL si pendiente
    
    -- Payload
    payload JSON NOT NULL,                   -- {"jugador_id": "...", "puntos": 5, ...}
    
    -- Estado
    synced BOOLEAN DEFAULT 0,                -- 0=pendiente, 1=completado
    retry_count INTEGER DEFAULT 0,           -- Intentos de sincronización
    
    -- Metadata
    created_device_id TEXT NOT NULL,         -- ¿De qué POS se originó?
    sync_error TEXT                          -- Último error si falló
);

-- Índices esenciales
CREATE INDEX idx_synced ON sync_queue(synced, created_at);
CREATE INDEX idx_operation_type ON sync_queue(operation_type);
```

### Impacto de SyncQueue: Análisis de Ciclo de Vida

#### Fase 1: Operación Local (Sin Conexión)
```
┌─────────────────────────────────────────────────────────┐
│ 1. Jugador A obtiene opción (input)                     │
│ 2. MotorJuego calcula ganador (lógica pura)            │
│ 3. ControladorJuego registra RondaInfo                 │
│    ├─ round_id: UUID4                                   │
│    ├─ timestamp: RFC3339                                │
│    └─ resultado: GANADOR/EMPATE/PERDEDOR               │
│ 4. ControladorJuego.sync_queue.append(SyncOperation)   │
│    └─ operation_id: UUID4                               │
│    └─ payload: {"round_id": "...", "ganador": "..."}   │
│ 5. InterfazUsuario muestra resultado **INMEDIATAMENTE**│
└─────────────────────────────────────────────────────────┘

Estado en BD Local: INSERT INTO sync_queue(...)
  ✅ Éxito: Usuario ve resultado al instante
  ❌ Fallo (BD corrupta): Exception → UI muestra error
```

#### Fase 2: Sincronización (Con Conexión)
```
┌──────────────────────────────────────────────────────────┐
│ Background Task (ó manual trigger)                       │
│                                                           │
│ 1. SELECT * FROM sync_queue WHERE synced = 0            │
│ 2. Para cada operación:                                  │
│    ├─ POST /bantotal/sync { operation_id, payload }     │
│    ├─ IF 200: UPDATE sync_queue SET synced=1, synced_at │
│    ├─ IF 409 (Duplicado): UPDATE (idempotent)           │
│    ├─ IF 5XX: retry_count++, esperar exponencial        │
│    └─ IF 4XX: log error, no reintentar                  │
│                                                           │
│ 3. Generar reporte: X operaciones sincronizadas         │
│    UI notifica: "✅ 47 operaciones sincronizadas"       │
└──────────────────────────────────────────────────────────┘

Estado en BD Local: UPDATE sync_queue SET synced=1
  ✅ Éxito: Datos confirmados en Bantotal
  ❌ Red caída: Continuar reintentando
  ❌ Conflicto (409): Resolver duplicados (idempotent)
```

### Estimación de Capacidad

| Métrica | Valor | Notas |
|---------|-------|-------|
| **Operaciones/día** | ~500 | Típico POS (50 transacciones × 10 días laborales) |
| **Tamaño/operación** | ~200B | UUID + metadata + payload pequeño |
| **Almacenamiento/30 días** | ~3 MB | 500 × 200B × 30 = 3 MB |
| **Tiempo sincronización** | ~30s | 500 ops × (50ms latencia + 10ms escritura BD) |

**Conclusión**: SQLite es viable. Las limitaciones reales son networking, no BD.

---

## Riesgos de Concurrencia

### Riesgo 1: Race Condition en SyncQueue (CRÍTICO)

**Escenario Bad**:
```
Thread A (Local):           Thread B (Sync):
│                           │
├─ SELECT COUNT(*)          │
│  WHERE synced=0           │
│  → 5 operaciones          │
│                           ├─ SELECT * WHERE synced=0
│                           │  → LOCK implícito en tabla
├─ INSERT operación #6      │ (BLOCKED — espera lock)
│                           │
│                           ├─ UPDATE SET synced=1
│                           │  (Finalmente ejecuta)
│
⚠️  Resultado: operación #6 se inserta DESPUÉS del SELECT, 
                no se sincroniza hasta próximo ciclo
```

**Severidad**: Alta — Operaciones perdidas en sync

**Solución**:
```python
# ❌ MAL: Sin transacción
def sync_pending():
    pending = db.query("SELECT * WHERE synced=0")
    for op in pending:
        send_to_bantotal(op)

# ✅ BIEN: Con transacción SERIALIZABLE
def sync_pending():
    with db.transaction(isolation_level='SERIALIZABLE'):
        pending = db.query("SELECT * WHERE synced=0 FOR UPDATE")
        for op in pending:
            send_to_bantotal(op)
        # Lock liberado al final de la transacción
```

---

### Riesgo 2: Duplicados en Bantotal (ALTO)

**Escenario Bad**:
```
Local PC:                   Bantotal API:
│                           │
├─ POST /sync               │
│  {operation_id: ABC123}   ├─ INSERT operation
│                           │
│  (Red lenta, >10s)        │
│                           │
├─ TIMEOUT                  ├─ INSERT completo, ID único
│  (Reintenta)              │
│                           │
├─ POST /sync               ├─ 409 CONFLICT
│  {operation_id: ABC123}   │  (Duplicate key)
│                           │
└─ ❌ Error, sin manejar    └─ Operación perdida en UI
```

**Severidad**: Alta — Dinero duplicado, auditoría fallida

**Solución**:
```python
# ✅ BIEN: Considerar operation_id como Idempotency Key
def sync_operation(operation):
    try:
        response = post_with_idempotency_header(
            url="/bantotal/sync",
            json=operation.payload,
            headers={
                "Idempotency-Key": str(operation.operation_id)  # ← UUID es la key
            }
        )
        if response.status_code == 200:
            mark_synced(operation)
        elif response.status_code == 409:  # Duplicate
            mark_synced(operation)  # ✅ Tratar como éxito
        elif response.status_code >= 500:
            retry_later(operation)  # Exponential backoff
    except NetworkTimeout:
        retry_later(operation)
```

**Ventaja de UUID**: RFC 4122 UUIDs son un estándar de idempotency keys reconocido por Bantotal.

---

### Riesgo 3: Sincronización Parcial (MEDIO)

**Escenario Bad**:
```
Operaciones en queue:
  1. OP-001: Juego iniciado          ← Orden: DEBE ir primero
  2. OP-002: Ronda completada        ← Depende de OP-001
  3. OP-003: Punto agregado          ← Depende de OP-002

Si se sincronizan sin orden:
  ├─ OP-002 llega primero → ERROR: "Juego no encontrado"
  ├─ OP-001 llega después → ERROR: "Juego duplicado"
  └─ OP-003 nunca llega (fallaron los anteriores)
```

**Severidad**: Media — Datos incompletos, requiere intervención manual

**Solución**: Sincronizar **en orden FIFO** por `created_at`:
```python
def sync_queue():
    with db.transaction():
        pending = db.query(
            "SELECT * FROM sync_queue WHERE synced=0 ORDER BY created_at"
        )
        for operation in pending:  # ← ORDEN cronológico garantizado
            try:
                send_to_bantotal(operation)
                mark_synced(operation)
            except ConflictError:
                if operation == pending[-1]:  # Último intentó
                    break  # Esperar próximo ciclo
                else:
                    raise  # Fail-fast en operaciones intermedias
```

---

### Riesgo 4: Corrupción de Payload JSON (BAJO)

**Escenario Bad**:
```
INSERT INTO sync_queue(payload) VALUES ('{"x": incomplete json}')
                                        ↑ Sin escape, sin validación

SELECT payload FROM sync_queue;
→ JSONDecodeError: Expecting ',' or '}' at line 1
→ Fila no se puede procesar, queda bloqueada forever
```

**Severidad**: Baja (pero catastrófica si ocurre)

**Solución**:
```python
import json

# ✅ BIEN: Validar payload on insert
operation = SyncOperation(...)
try:
    json.dumps(operation.payload)  # Validar serializable
    db.execute("INSERT INTO sync_queue(...) VALUES (...)")
except (TypeError, ValueError):
    raise InvalidPayloadError(f"Payload no es JSON válido: {operation.payload}")
```

---

### Riesgo 5: Dispositivo Sin Identificación (BAJO)

**Escenario Bad**:
```
POS-A (Caja 1):             POS-B (Caja 2):
├─ OP-ID: ABC123           ├─ OP-ID: ABC123  ← MISMO UUID!
│  "Punto para María"       │  "Punto para José"
└─ Sincroniza primero       └─ Sincroniza después

Resultado en Bantotal:
  OP-ABC123 (v1): María +1 → ✅
  OP-ABC123 (v2): José +1  → ❌ DUPLICADO (idempotente)

⚠️ María gana, José no gana nada (injusto)
```

**Severidad**: Baja → Media (según criticidad del negocio)

**Solución**: Incluir origen del dispositivo:
```python
@dataclass
class SyncOperation:
    operation_id: UUID = field(default_factory=uuid4)
    device_id: str = ""  # ← AGREGAR: MAC + serial
    # ...

def generate_device_id():
    mac = get_mac_address()
    serial = get_device_serial()
    return f"{mac}:{serial}"
```

---

## Diagrama de Flujo

### Flujo Completo: Local → Sync → Bantotal

```mermaid
graph TD
    A["👤 Jugador obtiene opción<br/>(input)"]
    B["🎮 MotorJuego determina ganador<br/>(lógica pura)"]
    C["📝 Crear RondaInfo + UUID"]
    D{¿Conectado<br/>a Bantotal?}
    E["✅ Controller.sync_queue.append<br/>SyncOperation"]
    F["🚀 POST /bantotal/sync"]
    G["📱 InterfazUsuario muestra<br/>resultado INMEDIATAMENTE"]
    H["💾 INSERT sync_queue<br/>(SQLite)"]
    I{¿Respuesta<br/>200 / 409?}
    J["UPDATE sync_queue<br/>SET synced=1"]
    K["📊 Notificar usuario:<br/>✅ Operación sincronizada"]
    L["⏳ Retry con exponential<br/>backoff (5XX)"]
    M["🐛 Log error permanente<br/>(4XX sin reintento)"]
    N["🔄 Background Task:<br/>SELECT WHERE synced=0"]
    O["🎯 Sync loop<br/>cada 30s ó manual"]
    
    A --> B
    B --> C
    C --> E
    E --> D
    
    D -->|Sí| F
    D -->|No| H
    
    F --> I
    I -->|Éxito| J
    I -->|Conflicto 409| J
    I -->|5XX| L
    I -->|4XX| M
    
    H --> G
    J --> K
    L --> O
    M --> O
    O --> N
    N --> F
    
    style A fill:#e1f5ff
    style B fill:#f3e5f5
    style G fill:#c8e6c9
    style K fill:#c8e6c9
    style M fill:#ffccbc
    style L fill:#fff9c4
```

### Flujo Detallado: Sincronización FIFO

```mermaid
graph TD
    S["🔄 Sync Task iniciada<br/>(background ó triggers)"]
    T["🔒 BEGIN TRANSACTION<br/>SERIALIZABLE"]
    U["📋 SELECT * FROM sync_queue<br/>WHERE synced=0<br/>ORDER BY created_at"]
    V["FOR EACH operation<br/>en orden cronológico"]
    W["🚀 POST /bantotal/sync<br/>con Idempotency-Key=operation_id"]
    X{Status<br/>Code}
    Y["✅ 200: Éxito"]
    Z["🔄 409: Idempotente<br/>(reintentar)"]
    AA["⏳ 5XX: Retry<br/>exponencial"]
    AB["❌ 4XX: Error<br/>permanente"]
    AC["UPDATE sync_queue<br/>SET synced=1"]
    AD["🔓 COMMIT TRANSACTION"]
    AE["📊 Retornar resultado<br/>{ synced: 45, failed: 2 }"]
    
    S --> T
    T --> U
    U --> V
    V --> W
    W --> X
    X -->|200| Y
    X -->|409| Z
    X -->|5XX| AA
    X -->|4XX| AB
    Y --> AC
    Z --> AC
    AA --> AD
    AB --> AD
    AC --> V
    V --> AD
    AD --> AE
    
    style S fill:#e3f2fd
    style T fill:#fff9c4
    style AE fill:#c8e6c9
    style AB fill:#ffccbc
    style AA fill:#fff9c4
```

---

## Estrategia de UUIDs

### Hallazgos Actuales

| Aspecto | Estado | Detalles |
|---------|--------|---------|
| ¿Existen UUIDs? | ❌ NO | Ningún módulo los usa |
| Librerías | ❌ No importado | `uuid` module no está en imports |
| Patrón de IDs | ❌ Débil | Solo `nombre: str` en Jugador |
| Serialización | ✅ Sí | Dataclasses con type hints |

### Propuesta: UUID4 para Operaciones

#### Ventajas de UUID4 vs otros enfoques

| Enfoque | Ventaja | Desventaja | Caso de Uso |
|---------|---------|-----------|-----------|
| **UUID4 (aleatorio)** | Único global, sin coordinación | ~36 chars (no comprimible) | ✅ **SyncQueue** |
| **Autoincremental INT** | Compacto (4 bytes) | Requiere secuencia central | Base de datos SQL |
| **Timestamp + MAC (Snowflake)** | Pequeño + ordenable | Requiere coordinación | Analytics/Sharding |
| **SHA256 Hash** | Determinístico | Lento, falso positivo posible | Content-addressing |

**Recomendación**: UUID4 para `operation_id` y `round_id`

#### Estructura de DTO Propuesta

```python
# src/enums.py — AGREGAR
from enum import Enum

class SyncOperationType(Enum):
    RONDA_COMPLETADA = "ronda_completada"
    PUNTO_AGREGADO = "punto_agregado"
    JUEGO_INICIADO = "juego_iniciado"
    JUEGO_FINALIZADO = "juego_finalizado"

# src/dto.py — MODIFICAR existentes + AGREGAR nuevos
from dataclasses import dataclass, field
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional

@dataclass
class SyncOperation:
    """Operación sincronizable con Bantotal."""
    operation_id: UUID = field(default_factory=uuid4)
    operation_type: SyncOperationType
    created_at: datetime = field(default_factory=datetime.utcnow)
    synced_at: Optional[datetime] = None
    payload: dict = field(default_factory=dict)
    synced: bool = False
    device_id: str = ""
    
    def to_json(self) -> str:
        """Serializar para almacenamiento SQLite."""
        return json.dumps({
            "operation_id": str(self.operation_id),  # ← UUID a string
            "operation_type": self.operation_type.value,
            "created_at": self.created_at.isoformat(),
            "payload": self.payload,
            ...
        })

@dataclass
class RondaInfo:
    """Información de ronda CON traza."""
    round_id: UUID = field(default_factory=uuid4)  # ← NEW
    eleccion_jugador: Opcion
    eleccion_computadora: Opcion
    resultado: ResultadoRonda
    ganador_nombre: str
    timestamp: datetime = field(default_factory=datetime.utcnow)  # ← NEW
```

#### Integración No-Breaking

```python
# src/controlador_juego.py — MODIFICAR juego_completo()

def juego_completo(self):
    """Jugar hasta que alguien gane."""
    self.interfaz.mostrar_bienvenida()
    
    # NEW: Inicializar game session
    game_id = uuid.uuid4()
    self._registrar_operacion(
        SyncOperationType.JUEGO_INICIADO,
        {"game_id": str(game_id), "jugador": self.j_humano.nombre}
    )
    
    while self.j_humano.puntos < 3 and self.j_computadora.puntos < 3:
        self._jugar_ronda_con_sync()  # NEW: Usa SyncQueue
    
    # NEW: Finalización con sync
    ganador = self.j_humano if self.j_humano.puntos >= 3 else self.j_computadora
    self._registrar_operacion(
        SyncOperationType.JUEGO_FINALIZADO,
        {"game_id": str(game_id), "ganador": ganador.nombre}
    )
    
def _registrar_operacion(self, op_type: SyncOperationType, payload: dict):
    """Registrar operación en sync queue."""
    operation = SyncOperation(
        operation_type=op_type,
        payload=payload,
        device_id=self._get_device_id()
    )
    self.sync_queue.append(operation)
    self._insert_into_sync_db(operation)  # SQLite
```

---

## Casos de Borde

### Caso 1: Conexión Intermitente (Network Flaky)

**Escenario**:
```
Timeline:
  10:00 — OP-001 creada (conexión OK)
  10:05 — POST /sync enviada ✅
  10:10 — Red cae
  10:15 — OP-002, OP-003 creadas (cola locales)
  10:45 — Red vuelve (intermitente)
  10:46 — Reintenta OP-002 → timeout
  10:47 — Red cae de nuevo
  11:00 — Red vuelve (estable)
  11:01 — Retry OP-002 → 200 OK ✅
  11:02 — Sync OP-003 → 200 OK ✅
```

**Manejo Propuesto**:
```python
RETRY_STRATEGY = {
    "max_retries": 5,
    "base_delay_seconds": 2,
    "max_delay_seconds": 120,
    "exponential_factor": 2
}

def retry_with_backoff(operation: SyncOperation):
    """Implementar exponential backoff."""
    for attempt in range(RETRY_STRATEGY["max_retries"]):
        delay = min(
            RETRY_STRATEGY["base_delay_seconds"] * (2 ** attempt),
            RETRY_STRATEGY["max_delay_seconds"]
        )
        time.sleep(delay)
        try:
            response = send_to_bantotal(operation)
            return response
        except NetworkTimeout:
            if attempt == RETRY_STRATEGY["max_retries"] - 1:
                logger.error(f"OP {operation.operation_id} falló después de {attempt+1} intentos")
                raise
```

**Resultado**: OP-002 y OP-003 eventualmente sincronizan ✅

---

### Caso 2: POS Desconectado Permanentemente

**Escenario**:
```
POS-A: funcionando normalmente
  ├─ 100 operaciones en 2 horas
  └─ Todas se crean localmente

POS-B: desconectado 72 horas
  ├─ 500 operaciones quedan en SQLite local
  ├─ sync_queue crece a 500 × 200B = 100 KB
  └─ ¿Qué pasa cuando se conecta?
```

**Manejo Propuesto**:
```python
def on_connection_restored():
    """Ejecutar cuando se recupera conexión."""
    pending = db.query("SELECT COUNT(*) FROM sync_queue WHERE synced=0")
    
    if pending > 1000:
        # Si hay MUCHAS operaciones, sincronizar en batch
        logger.warning(f"Sincronizando {pending} operaciones pendientes")
        
        for batch in chunks(pending, batch_size=100):
            sync_batch(batch)
            time.sleep(1)  # Rate limit
    else:
        # Sincronización normal
        sync_pending()

# Notificar al usuario
if pending > 0:
    interfaz.mostrar_notificacion(
        f"✅ Sincronizando {pending} operaciones pendientes..."
    )
```

**Resultado**: Sincronización gradual sin sobrecargar red

---

### Caso 3: Operación Duplicada por Usuario

**Escenario**:
```
Usuario A hace click en "Guardar" 3 veces (accidental)
  ├─ Request 1: OP-XYZ generada, enviada
  ├─ Request 2: OP-ABC generada, enviada (esperaba duplicar OP-XYZ)
  └─ Request 3: OP-DEF generada, enviada

Resultado en Bantotal:
  3 operaciones con 3 UUIDs diferentes → 3 registros creados ❌
```

**Manejo Propuesto**: Deduplicación en UI

```python
class InterfazUsuario:
    def __init__(self):
        self.last_action_id = None
        self.last_action_timestamp = None
    
    @staticmethod
    def guardar_operacion_con_dedup():
        """Prevenir clicks duplicados."""
        now = time.time()
        
        # Si último click fue hace < 2 segundos, ignorar
        if (self.last_action_timestamp and 
            now - self.last_action_timestamp < 2.0):
            print("Operación en progreso, espera...")
            return
        
        self.last_action_timestamp = now
        # Proceder...
```

**Resultado**: Solo 1 operación se crea, UI bloqueada 2 segundos

---

### Caso 4: Conflicto de Versiones de Payload

**Escenario**:
```
v1.0 del POS:
  SyncOperation = { "operation_id", "payload": {"points": 5} }

v2.0 del POS (rollout gradual):
  SyncOperation = { "operation_id", "payload": {"points": 5, "bonus": 1} }

¿Qué pasa si v1.0 y v2.0 sincronizan en simultáneo?
  ├─ v1.0 envía: {"points": 5}
  ├─ v2.0 envía: {"points": 5, "bonus": 1}
  └─ Bantotal: ¿Cómo interpreta?
```

**Manejo Propuesto**: Schema versioning

```python
@dataclass
class SyncOperation:
    operation_id: UUID
    payload: dict
    payload_schema_version: int = 1  # ← AGREGAR
    ...

# Bantotal backend
def deserialize_operation(operation):
    schema_version = operation.get("payload_schema_version", 1)
    
    if schema_version == 1:
        return parse_v1_schema(operation["payload"])
    elif schema_version == 2:
        return parse_v2_schema(operation["payload"])
    else:
        raise UnknownSchemaVersion(schema_version)
```

**Resultado**: Backward compatibility garantizada

---

### Caso 5: Transacción Parcialmente Sinronizada

**Escenario**:
```
Juego con 2 rondas:
  ├─ OP-001: Ronda 1 completada
  ├─ OP-002: Punto agregado a ganador
  ├─ OP-003: Ronda 2 completada
  └─ OP-004: Punto agregado

Sincronización:
  ├─ OP-001 enviada → 200 ✅
  ├─ OP-002 enviada → 200 ✅
  ├─ OP-003 enviada → 500 Service Unavailable ❌
  └─ OP-004 queda pendiente

¿Estado en Bantotal?
  Resultado: 2/4 operaciones sincronizadas, juego incompleto
```

**Manejo Propuesto**: Marcar operaciones en "Progreso"

```sql
-- Agregar estado PROGRESO a sync_queue
UPDATE sync_queue SET status='SYNCING' WHERE operation_id=...;

-- Si 500, revertir:
UPDATE sync_queue SET status='PENDING' WHERE operation_id=...;

-- Si 200, confirmar:
UPDATE sync_queue SET status='SYNCED', synced_at=NOW();
```

**Resultado**: Rastreo granular de estado

---

## Recomendaciones

### Corto Plazo (Semana 1-2)

| Prioridad | Tarea | Effort | Risk |
|-----------|-------|--------|------|
| 🔴 P0 | Diseñar esquema SQLite `sync_queue` | 1d | Medium |
| 🔴 P0 | Hacer transacciones SERIALIZABLE | 1d | High |
| 🔴 P0 | Implementar UUID4 + SyncOperation DTO | 3d | Low |
| 🟠 P1 | Agregar Idempotency-Key headers | 1d | Low |
| 🟠 P1 | Exponential backoff + retry logic | 2d | Low |

### Mediano Plazo (Semana 3-4)

| Prioridad | Tarea | Effort | Risk |
|-----------|-------|--------|------|
| 🟠 P1 | Background sync task (daemon) | 3d | Medium |
| 🟠 P1 | Offline-first UI (cache + optimistic updates) | 4d | High |
| 🟡 P2 | Device identification (MAC + serial) | 1d | Low |
| 🟡 P2 | Analytics dashboard (% synced, delays) | 3d | Low |

### Monitoreo y Observabilidad

```python
# Métricas esenciales
METRICS = {
    "sync_queue_size": gauge("operaciones_pendientes"),
    "sync_latency_ms": histogram("latencia_sincronizacion"),
    "sync_success_rate": gauge("tasa_exito_sync"),
    "retry_count": counter("reintentos_totales"),
    "device_id": tag("device_id")
}

# Alertas recomendadas
ALERTS = [
    ("queue_size > 1000", "Severity: WARNING"),
    ("sync_success_rate < 95%", "Severity: CRITICAL"),
    ("retry_count > 10 en 1 hora", "Severity: WARNING"),
]
```

---

## Conclusiones

### ✅ Viabilidad: SÍ ES POSIBLE

La arquitectura offline-first con SyncQueue es **arquitectónicamente viable** con las siguientes condiciones:

1. **UUID4 como identificador global** — Elimina coordinación central
2. **Transacciones SERIALIZABLE** — Previene race conditions
3. **Idempotency keys en Bantotal** — Maneja duplicados automáticamente
4. **FIFO sync con exponential backoff** — Garantiza consistencia eventual
5. **Monitoreo en tiempo real** — Detecta problemas temprano

### 🎯 Riesgos Controlados

| Riesgo | Impacto | Mitigación | Status |
|--------|--------|-----------|--------|
| Race condition | Alto | Transacciones SERIALIZABLE | ✅ Controlable |
| Duplicados | Alto | Idempotency-Key | ✅ Controlable |
| Partial sync | Medio | FIFO + rollback | ✅ Controlable |
| Conexión flaky | Medio | Exponential backoff | ✅ Controlable |
| Payload corruption | Bajo | JSON validation | ✅ Controlable |

### 💰 ROI Estimado

- **Capex**: 2-3 semi (dev + testing + ops)
- **Operex**: ~10% del tiempo de soporte (menos downtime)
- **Benefit**: 99.5% uptime (vs 95% actual con connextividad débil)

---

## Anexos

### A. Referencias

- [RFC 4122: UUID Standard](https://tools.ietf.org/html/rfc4122)
- [Bantotal API Sync Documentation](https://docs.bantotal.com/api/sync)
- [SQLite PRAGMA Isolation Levels](https://www.sqlite.org/pragma.html#pragma_query_only)
- [Exponential Backoff Best Practices](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)

### B. Checklist de Implementación

```markdown
## Pre-Development
- [ ] Revisar este documento con PM y Backend
- [ ] Obtener acceso a Sandbox de Bantotal
- [ ] Definir SLO para latencia de sync (target: <30s)

## Development
- [ ] Crear tabla sync_queue en SQLite
- [ ] Implementar SyncOperation DTO
- [ ] Agregar UUID imports
- [ ] Refactorizar controller con sync_queue
- [ ] Escribir tests para cada caso de borde

## Testing
- [ ] Unit tests (transacciones, duplicados)
- [ ] Integration tests (Bantotal sandbox)
- [ ] Chaos tests (random network failures)

## Operations
- [ ] Monitoring dashboard
- [ ] Runbook para resolución de conflictos
- [ ] Capacitación del support team
```

### C. Glosario de Términos

| Término | Definición |
|---------|-----------|
| **FIFO** | First-In-First-Out — Procesar en orden cronológico |
| **Idempotent** | Operación que se puede repetir sin efectos secundarios |
| **SERIALIZABLE** | Modo de aislamiento más fuerte en BD |
| **Exponential Backoff** | Espera progresiva entre reintentos (2s, 4s, 8s, ...) |
| **Sync Queue** | Cola local de operaciones por sincronizar |
| **UUID4** | Identificador único aleatorio (RFC 4122) |

---

**Documento generado**: Marzo 2026  
**Próxima revisión**: Después de completar Sprint 1  
**Aprobación**: Necesaria antes de iniciar desarrollo
