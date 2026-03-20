# 🏗️ Arquitectura para Copilot - Instrucciones de Generación de Código

**Propósito**: Guía rápida para que GitHub Copilot genere código coherente con la arquitectura del proyecto.

> **Para teoría completa y principios SOLID**, consulta [solid-principles.md](../docs/solid-principles.md).

---

## 🎯 Sistema de Capas (Arquitectura Actual)

```
InterfazUsuario (src/interfaz_usuario.py)         ← I/O (input/print)
       ↓
ControladorJuego (src/controlador_juego.py)       ← Orquestación
       ↓
MotorJuego (src/motor_juego.py) + Jugador         ← Lógica pura
       ↓
Enums (src/enums.py)                              ← Tipos/constantes
```

**Regla de oro**: Cada capa SÓ depende de las capas ABAJO. Nunca hacia arriba.

---

## 📝 Patrones Específicos del Proyecto

### 1. Generar Código para `InterfazUsuario`

**Restricciones**:
- ✅ SOLO `print()` e `input()`
- ✅ `@staticmethod` para métodos
- ✅ Sin lógica de decisión
- ❌ Nunca acceder a MotorJuego o Controlador
- ❌ Nunca llamar métodos que no sean de presentación

**Template**:
```python
class InterfazUsuario:
    @staticmethod
    def mostrar_ACCION(dato):
        """Mostrar algo — SIN lógica."""
        print(f"Mensaje: {dato}")
    
    @staticmethod
    def obtener_COSA():
        """Pedir entrada — SIN procesar."""
        return input("Pregunta: ").strip()
```

---

### 2. Generar Código para `MotorJuego`

**Restricciones**:
- ✅ `@staticmethod` (NO instancia)
- ✅ **Funciones puras** (entrada → salida, sin cambios de estado)
- ✅ Type hints COMPLETOS
- ✅ Todos los parámetros con tipo
- ✅ Retorno con tipo definido
- ❌ NUNCA print() ni input()
- ❌ NUNCA importar InterfazUsuario ni Controlador
- ❌ NUNCA cambiar estado global

**Template**:
```python
class MotorJuego:
    @staticmethod
    def nombre_accion(param1: Tipo1, param2: Tipo2) -> TipoRetorno:
        """Docstring: qué hace, qué retorna.
        
        Args:
            param1: Descripción
            param2: Descripción
        
        Returns:
            Descripción de retorno
        """
        # Lógica PURA
        return resultado
```

**Ejemplos correctos**:
```python
# ✅ Lógica pura
@staticmethod
def determinar_ganador(op1: Opcion, op2: Opcion) -> ResultadoRonda:
    if op1 == op2:
        return ResultadoRonda.EMPATE
    # ...

# ❌ NO PURO
@staticmethod
def determinar_ganador(op1, op2):
    print(f"Comparando {op1}")  # I/O — MAL
    resultado = calcular()
    archivo.write(resultado)   # I/O — MAL
    return resultado
```

---

### 3. Generar Código para `ControladorJuego`

**Responsabilidad**: Orquestar llamadas a otras capas.

**Restricciones**:
- ✅ Llamar `Jugador.obtener_eleccion()`
- ✅ Llamar `MotorJuego.determinar_ganador()`
- ✅ Llamar `InterfazUsuario.mostrar_resultado()`
- ✅ Manejar excepciones con try/except
- ✅ Flujo claro: línea 1 → línea 2 → línea 3
- ❌ NUNCA lógica de negocio (esa es MotorJuego)
- ❌ NUNCA print() directo (esa es InterfazUsuario)
- ❌ NUNCA input() directo (esa es InterfazUsuario)

**Template**:
```python
class ControladorJuego:
    def __init__(self, interfaz: InterfazUsuario, motor: MotorJuego, j1, j2):
        self.interfaz = interfaz
        self.motor = motor
        self.j1 = j1
        self.j2 = j2
    
    def ejecutar_ACCION(self):
        """Orquestar: obtener → procesar → mostrar."""
        try:
            # 1. OBTENER (de Jugador)
            dato1 = self.j1.obtener_eleccion()
            dato2 = self.j2.obtener_eleccion()
            
            # 2. PROCESAR (MotorJuego)
            resultado = self.motor.determinar_ganador(dato1, dato2)
            
            # 3. MOSTRAR (InterfazUsuario)
            self.interfaz.mostrar_resultado(resultado)
        
        except Exception as e:
            self.interfaz.mostrar_error(str(e))
```

---

### 4. Generar Código para `Jugador` (Abstract)

**Restricciones**:
- ✅ SIEMPRE `from abc import ABC, abstractmethod`
- ✅ Class hereda de `ABC`
- ✅ Métodos tienen `@abstractmethod`
- ✅ Type hints en TODO
- ❌ NUNCA lógica de I/O en la clase base
- ❌ NUNCA crear instancias de Jugador (es abstracta)

**Template**:
```python
from abc import ABC, abstractmethod
from .enums import Opcion

class Jugador(ABC):
    """Interfaz abstracta para jugadores."""
    
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.puntos = 0
    
    @abstractmethod
    def obtener_eleccion(self) -> Opcion:
        """Retorna la opción del jugador."""
        pass
    
    def agregar_punto(self) -> None:
        """Incrementar puntos."""
        self.puntos += 1

class JugadorHumano(Jugador):
    def obtener_eleccion(self) -> Opcion:
        # AQUÍ sí puede usar InterfazUsuario o input()
        entrada = input("Tu opción: ")
        return self.convertir_entrada(entrada)

class JugadorComputadora(Jugador):
    def obtener_eleccion(self) -> Opcion:
        # SIN I/O (random es OK)
        return random.choice([Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA])
```

---

### 5. Generar Código para `Enums`

**Restricciones**:
- ✅ SOLO enumeraciones y constantes
- ✅ Dataclasses si es para datos (DTOs)
- ✅ Type hints en TODO
- ❌ NUNCA lógica
- ❌ NUNCA I/O
- ❌ NUNCA importar otros módulos (excepto `enum`, `dataclasses`)

**Template**:
```python
from enum import Enum
from dataclasses import dataclass

class Opcion(Enum):
    """Opciones del juego."""
    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERA = "tijera"

class Resultado(Enum):
    """Resultados posibles."""
    JUGADOR = "jugador_gana"
    COMPUTADORA = "computadora_gana"
    EMPATE = "empate"

@dataclass
class RondaInfo:
    """DTO: Información de una ronda."""
    eleccion1: Opcion
    eleccion2: Opcion
    resultado: Resultado
```

---

## ✅ Checklist ANTES de Generar

Cuando Copilot genere código, verifica:

- [ ] ¿Está en el archivo correcto? (UI → interfaz_usuario.py, etc.)
- [ ] ¿Tiene type hints COMPLETOS?
- [ ] ¿Respeta las restricciones de capa?
- [ ] ¿Si es MotorJuego, es función pura (sin side effects)?
- [ ] ¿Si es UI, SOLO tiene print/input?
- [ ] ¿Si es Controlador, solo orquesta?
- [ ] ¿Tiene docstrings?
- [ ] ¿No hay dependencias circulares?
- [ ] ¿No hay I/O donde no debe?

---

## 🔗 Referencias

- [Teoría Completa: SOLID Principles](../docs/solid-principles.md)
- [Estructura de Proyecto](../docs/project-structure.md)
- [Convención de Commits](./commit-style.md)
- [Reglas de Tests](./test-rules.md)
