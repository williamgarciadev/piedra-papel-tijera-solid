# 📁 Estructura de Proyecto

Una guía para organizar archivos y directorios de forma limpia, mantenible y escalable.

## 📋 Tabla de Contenidos

1. [Principios Generales](#principios-generales)
2. [Estructura Recomendada](#estructura-recomendada)
3. [Raíz Limpia](#raíz-limpia)
4. [Directorio `src/`](#directorio-src)
5. [Directorio `tests/`](#directorio-tests)
6. [Directorio `tasks/`](#directorio-tasks)
7. [Archivos de Configuración](#archivos-de-configuración)
8. [Estrategias de Limpieza Automática](#estrategias-de-limpieza-automática)
9. [Anti-patrones Comunes](#anti-patrones-comunes)

---

## Principios Generales

### 1. **Raíz Limpia** (Root Clean)

La raíz del proyecto debe contener **SOLO** archivos esenciales:
- Archivos de configuración necesarios (`.gitignore`, `pyproject.toml`, etc.)
- README principal
- Puntos de entrada (`main.py`)
- Nada más

**¿Por qué?** Un desarrollador que clona el repo debe ver claramente qué es el proyecto sin "ruido" visual.

### 2. **Coherencia Visual**

La estructura debe ser intuítiva. Si abro la carpeta, debo SABER qué esperar:
- `src/` → código fuente
- `tests/` → tests
- `docs/` → documentación
- `scripts/` → scripts utilitarios
- `.github/` → configuración de GitHub

### 3. **Escalabilidad Horizontal**

La estructura debe crecer sin problemas:
- ¿Agregar nuevo módulo? → Nueva carpeta en `src/`
- ¿Nuevas dependencias? → `requirements.txt` o `pyproject.toml`
- ¿Nuevos tests? → `tests/{modulo}/`

### 4. **Separación de Responsabilidades**

- **Código fuente**: `src/`
- **Tests**: `tests/`
- **Documentación**: `docs/`
- **Configuración**: `.github/`, raíz
- **Artefactos generados**: `.build/`, `__pycache__/` (ignorados en `.gitignore`)

---

## Estructura Recomendada

```
HolaMundo/
├── 📝 README.md                    # Descripción del proyecto
├── 🔧 pyproject.toml               # Configuración de Python
├── 📋 requirements.txt              # Dependencias
├── 🚫 .gitignore                    # Archivos a ignorar en Git
├── 🐍 main.py                       # Punto de entrada principal
│
├── 📁 .github/
│   ├── 📁 workflows/               # Acciones de GitHub (CI/CD)
│   ├── 📁 docs/                    # Documentación modular
│   │   ├── solid-principles.md     # ✅ Principios SOLID
│   │   ├── project-structure.md    # 👈 Estructura de proyecto
│   │   └── version-control.md      # Gestión de versiones
│   └── copilot-instructions.md     # Instrucciones del agente IA
│
├── 📁 src/                         # Código fuente principal
│   ├── __init__.py                 # Hace src/ un paquete Python
│   ├── motor_juego.py              # Lógica central del juego
│   ├── jugador.py                  # Gestión de jugadores
│   ├── interfaz_usuario.py         # UI/Entrada/Salida
│   ├── controlador_juego.py        # Orquestación
│   ├── enums.py                    # Enumeraciones (Movimientos, Estados)
│   └── __pycache__/                # Compilados de Python (ignorar)
│
├── 📁 tests/                       # Tests unitarios y de integración
│   ├── __init__.py
│   ├── test_motor_juego.py         # Tests de MotorJuego
│   ├── test_jugador.py             # Tests de Jugador
│   ├── test_interfaz_usuario.py    # Tests de InterfazUsuario
│   └── conftest.py                 # Fixtures compartidas (pytest)
│
├── 📁 tasks/                       # Documentación de tareas
│   └── todo.md                     # Lista de tareas del proyecto
│
├── 📁 output/                      # Artefactos generados (no commitar)
│   ├── logs/
│   └── reports/
│
└── 📁 scripts/                     # Scripts utilitarios
    ├── setup.py                    # Script de configuración
    └── clean.sh                    # Script de limpieza

```

---

## Raíz Limpia

### ✅ DEBE Estar en la Raíz

```
HolaMundo/
├── README.md               # Descripción principal
├── pyproject.toml          # Config de Python
├── requirements.txt        # Dependencias
├── .gitignore              # Archivo marcado por Git
├── .github/                # Configuración de GitHub
├── main.py                 # ÚNICO entry point en raíz
├── src/                    # Código fuente
└── tests/                  # Tests
```

### ❌ NUNCA en la Raíz

```
❌ config.py               # → src/config.py
❌ utils.py               # → src/utils/
❌ helpers.py             # → src/helpers/
❌ test_algo.py           # → tests/test_algo.py
❌ setup.py               # → scripts/setup.py (a menos que sea setuptools)
❌ build/                 # → .gitignore (ignora artefactos)
❌ dist/                  # → .gitignore
❌ *.egg-info/            # → .gitignore
❌ .venv/                 # → .gitignore (virtual env)
❌ output.json            # → output/ o .gitignore
❌ debug_log.txt          # → output/logs/
```

### Cómo Mantener la Raíz Limpia

**Regla**: Si un archivo NO es:
1. Configuración esencial del proyecto (`.gitignore`, `README.md`, `pyproject.toml`)
2. Punto de entrada (`main.py`)
3. Una carpeta de módulos (`src/`, `tests/`, `docs/`)

**→ MUÉVELO a su lugar apropiado.**

**Ejemplo**:
- `versiones.py` en raíz → `src/utils/versiones.py`
- `test_movimiento.py` → `tests/test_movimiento.py`
- `salida.txt` → `output/salida.txt` (y agregarlo a `.gitignore`)

---

## Directorio `src/`

### Propósito
Contiene **TODO** el código fuente del proyecto. Es el "corazón" de la aplicación.

### Estructura Interna

```
src/
├── __init__.py                    # Hace src/ un paquete Python
├── enums.py                       # Constantes y enumeraciones
├── motor_juego.py                 # Lógica del juego
├── jugador.py                     # Clases de Jugador
├── interfaz_usuario.py            # UI
├── controlador_juego.py           # Orquestación
│
├── estrategias/                   # (Si crece) Nuevas estrategias de IA
│   ├── __init__.py
│   ├── estrategia_base.py
│   ├── estrategia_aleatoria.py
│   └── estrategia_minimax.py
│
├── persistencia/                  # (Si crece) Guardado/Carga de datos
│   ├── __init__.py
│   ├── repositorio_jugador.py
│   └── persistidor_archivos.py
│
└── __pycache__/                   # Compilados (IGNORAR en .gitignore)
```

### Convenciones

| Elemento | Convención | Ejemplo |
|----------|-----------|---------|
| **Módulos** | `nombre_del_modulo.py` | `motor_juego.py`, `interfaz_usuario.py` |
| **Clases** | `PascalCase` | `MotorJuego`, `JugadorHumano` |
| **Funciones** | `snake_case` | `obtener_entrada()`, `determinar_ganador()` |
| **Constantes** | `UPPER_SNAKE_CASE` | `MOVIMIENTOS_VALIDOS`, `PUNTOS_POR_VICTORIA` |
| **Carpetas** | `snake_case` | `estrategias/`, `persistencia/` |

### Ejemplo de Módulo Bien Estructurado

**`src/motor_juego.py`**:
```python
"""
Módulo del motor de juego.

Responsabilidades:
- Lógica de determinación de ganador
- Gestión de rondas y puntuación
- Validación de movimientos

Exposiciones públicas:
- MotorJuego (clase principal)
"""

from enum import Enum
from typing import Tuple

class Movimiento(Enum):
    """Movimientos válidos en el juego."""
    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERA = "tijera"

class MotorJuego:
    """Gestiona la lógica del juego PiedraPapelTijera."""
    
    def __init__(self):
        self.rondas_jugadas = 0
        self.puntuacion_j1 = 0
        self.puntuacion_j2 = 0
    
    def determinar_ganador(self, mov1: Movimiento, mov2: Movimiento) -> str:
        """Determina el ganador entre dos movimientos."""
        ...

class ResultadoRonda:
    """DTO (Data Transfer Object) para resultado de ronda."""
    def __init__(self, ganador: str, movimiento_j1: Movimiento, movimiento_j2: Movimiento):
        self.ganador = ganador
        self.movimiento_j1 = movimiento_j1
        self.movimiento_j2 = movimiento_j2
```

---

## Directorio `tests/`

### Propósito
Contiene **TODO** el código de pruebas. Debe ser un espejo de `src/` en estructura.

### Estructura

```
tests/
├── __init__.py
├── conftest.py                    # Fixtures compartidas de pytest
├── test_motor_juego.py            # Tests para src/motor_juego.py
├── test_jugador.py                # Tests para src/jugador.py
├── test_interfaz_usuario.py       # Tests para src/interfaz_usuario.py
├── test_controlador_juego.py      # Tests para src/controlador_juego.py
│
├── estrategias/                   # (Si crece src/estrategias/)
│   ├── __init__.py
│   ├── test_estrategia_base.py
│   └── test_estrategia_aleatoria.py
│
└── fixtures/                      # (Opcional) Datos de prueba compartidos
    ├── __init__.py
    ├── movimientos.json
    └── jugadores_mock.json
```

### Convenciones de Tests

| Aspecto | Convención | Ejemplo |
|--------|-----------|---------|
| **Archivos de test** | `test_{modulo}.py` | `test_motor_juego.py` |
| **Clases de test** | `Test{Clase}` | `TestMotorJuego`, `TestJugador` |
| **Métodos de test** | `test_{funcionalidad}` | `test_determinar_ganador_piedra_gana_a_tijera` |
| **Fixtures** | `fixture_{nombre}` | `fixture_motor_juego`, `fixture_jugador_valido` |

### Ejemplo de Test

**`tests/test_motor_juego.py`**:
```python
"""Tests para el módulo MotorJuego."""

import pytest
from src.motor_juego import MotorJuego, Movimiento, ResultadoRonda

class TestMotorJuego:
    """Pruebas para la clase MotorJuego."""
    
    @pytest.fixture
    def motor(self):
        """Fixture: Instancia limpia de MotorJuego."""
        return MotorJuego()
    
    def test_piedra_gana_a_tijera(self, motor):
        """Verifica que piedra vence a tijera."""
        resultado = motor.determinar_ganador(
            Movimiento.PIEDRA,
            Movimiento.TIJERA
        )
        assert resultado == "Ganador: Jugador 1"
    
    def test_empate_con_mismo_movimiento(self, motor):
        """Verifica que el mismo movimiento resulta en empate."""
        resultado = motor.determinar_ganador(
            Movimiento.PIEDRA,
            Movimiento.PIEDRA
        )
        assert resultado == "Empate"

def test_motor_registra_ronda(motor):
    """Test a nivel de función (alternativa)."""
    motor.registrar_ronda()
    assert motor.rondas_jugadas == 1
```

---

## Directorio `tasks/`

### Propósito
Documentación de **tareas, planes y progreso** del proyecto.

### Contenido

```
tasks/
└── todo.md                # Plan principal con checklist
```

### Formato de `todo.md`

```markdown
# Plan de Trabajo: [Título]

## 📝 Resumen
Descripción breve de lo que se implementa.

## 🎯 Objetivos
- [ ] Objetivo 1
- [ ] Objetivo 2

## 📋 Fases

### Fase 1: Preparación
- [ ] Tarea 1.1
- [ ] Tarea 1.2

### Fase 2: Implementación
- [ ] Tarea 2.1
- [ ] Tarea 2.2

### Fase 3: Testing
- [ ] Tarea 3.1

## ✅ Revisión Final
(Se completa al finalizar)

### Resumen de Cambios
- Cambio 1
- Cambio 2

### Archivos Modificados
- src/archivo1.py
- src/archivo2.py

### Notas Importantes
- Nota 1
- Nota 2
```

---

## Archivos de Configuración

### En la Raíz

#### 1. **`.gitignore`**
Especifica qué archivos NO deben versionarse.

```gitignore
# Ambiente Python
.venv/
venv/
env/
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Distribución / empaquetado
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Artefactos generados
output/
logs/
*.log
*.txt~

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS específicos
.DS_Store
Thumbs.db
```

#### 2. **`pyproject.toml`**
Configuración moderna de Python (PEP 517/518).

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "hola-mundo"
version = "0.1.0"
description = "Juego de Piedra-Papel-Tijera"
authors = [
    {name = "Tu Nombre", email = "tu_email@ejemplo.com"},
]
requires-python = ">=3.9"
dependencies = [
    "pytest>=7.0",
]

[project.optional-dependencies]
dev = [
    "black>=23.0",
    "pylint>=2.0",
    "mypy>=1.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
```

#### 3. **`requirements.txt`**
Dependencias instalables (alternativa a `pyproject.toml`).

```
pytest>=7.0
pylint>=2.0
black>=23.0
```

---

## Estrategias de Limpieza Automática

### Script de Limpieza: `scripts/clean.sh`

```bash
#!/bin/bash
# Script para limpiar artefactos generados

echo "Limpiando artefactos de Python..."

# Eliminar __pycache__
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null

# Eliminar .pyc
find . -type f -name "*.pyc" -delete

# Eliminar .egg-info
find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null

# Eliminar .pytest_cache
find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null

# Eliminar build/
rm -rf build/ dist/

echo "✅ Limpieza completada"
```

**Uso**:
```bash
chmod +x scripts/clean.sh
./scripts/clean.sh
```

### GitHub Actions para Limpieza Automática

**`.github/workflows/cleanup.yml`**:
```yaml
name: Cleanup Artifacts
on:
  push:
    branches: [main, develop]

jobs:
  cleanup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Limpiar __pycache__
        run: find . -type d -name __pycache__ -exec rm -rf {} +
      
      - name: Limpiar .pyc
        run: find . -type f -name "*.pyc" -delete
      
      - name: Commit cambios
        run: |
          git config user.name "GitHub Actions"
          git config user.email "actions@github.com"
          git add -A
          git commit -m "chore: cleanup artifacts" || exit 0
          git push
```

### Pre-commit Hook

**`.git/hooks/pre-commit`** (crear manualmente):
```bash
#!/bin/bash
# Limpia artefactos antes de cada commit

echo "Removiendo artefactos..."
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete

echo "✅ Pre-commit cleanup completado"
exit 0
```

**Instalar**:
```bash
chmod +x .git/hooks/pre-commit
```

---

## Anti-patrones Comunes

### ❌ 1. Raíz Desordenada

```
HolaMundo/
├── main.py
├── config.py          # ❌ Debe estar en src/
├── utils.py           # ❌ Debe estar en src/utils/
├── test_motor.py      # ❌ Debe estar en tests/
├── OLD_VERSION.py     # ❌ Eliminar o mover a archive/
├── setup.py           # ❌ Si no es setuptools, mover a scripts/
├── build/             # ❌ Debe estar en .gitignore
└── dist/              # ❌ Debe estar en .gitignore
```

### ❌ 2. Nombres Ambiguos

```
src/
├── datos.py           # ¿Qué datos?
├── funciones.py       # ¿Qué funciones?
├── misc.py            # ❌ Catchall — NUNCA usar
└── utils.py           # Muy genérico — mejor utils/comunes/ o utils/validacion/
```

### ❌ 3. Estructura Profunda Innecesaria

```
src/
└── juego/
    └── core/
        └── logica/
            └── motor.py  # Demasiada profundidad
            
✅ MEJOR:
src/
├── motor_juego.py
├── jugador.py
└── estrategias/       # Solo si hay múltiples
    ├── base.py
    └── ia.py
```

### ❌ 4. Tests Fuera de la Carpeta

```
test_motor.py         # ❌ En raíz
test_jugador.py       # ❌ En raíz

✅ CORRECTO:
tests/
├── test_motor_juego.py
└── test_jugador.py
```

### ❌ 5. Archivos Generados Sin Ignorar

```
output.json          # ❌ Entra en Git
debug_log.txt        # ❌ Entra en Git

✅ CORRECTO:
output/               # Carpeta para artefactos
├── output.json
└── debug_log.txt
# Y agregar output/ a .gitignore
```

---

## Checklist de Estructura

Antes de dar un proyecto por "bien estructurado", verifica:

- [ ] ¿Raíz contiene SOLO archivos esenciales? (README, config, main.py)
- [ ] ¿TODO el código fuente está en `src/`?
- [ ] ¿TODO los tests están en `tests/`?
- [ ] ¿Los módulos tienen nombres descriptivos? (`motor_juego.py`, no `logica.py`)
- [ ] ¿Las clases siguen PascalCase? (`MotorJuego`, no `motor_juego`)
- [ ] ¿Las funciones siguen snake_case? (`obtener_entrada()`, no `obtenerEntrada()`)
- [ ] ¿Hay `.gitignore` completo?
- [ ] ¿Existe `.github/docs/` con documentación modular?
- [ ] ¿Los artefactos generados están en `output/` e ignorados?
- [ ] ¿No hay archivos "viejos" o "de prueba" sin propósito?
- [ ] ¿La estructura es predecible para alguien que la ve por primera vez?

---

## Quick Reference

| Pregunta | Respuesta |
|----------|-----------|
| ¿Dónde va el código? | `src/` |
| ¿Dónde van los tests? | `tests/` |
| ¿Dónde va la documentación? | `.github/docs/` |
| ¿Dónde van los scripts utilitarios? | `scripts/` |
| ¿Dónde van artefactos generados? | `output/` o `.gitignore` |
| ¿Qué va en raíz? | README, config, main.py, nada más |
| ¿Cómo nomino un archivo? | `nombre_del_modulo.py` (snake_case) |
| ¿Cómo nomino una clase? | `NombreClase` (PascalCase) |
| ¿Cómo nomino una función? | `nombre_funcion()` (snake_case) |
| ¿Cómo ignoro archivos? | `.gitignore` en raíz |

---

## Recursos

- [PEP 8 - Style Guide for Python Code](https://pep8.org/)
- [setuptools Documentation](https://setuptools.pypa.io/)
- [pytest Best Practices](https://docs.pytest.org/)
- [Git Ignore Best Practices](https://github.com/github/gitignore)