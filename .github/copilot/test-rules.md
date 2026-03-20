# 🧪 Reglas de Generación de Tests para GitHub Copilot

Instrucciones para que Copilot genere tests de calidad profesional usando pytest.

## Estructura Base

Todos los tests deben seguir este patrón:

```python
"""
Tests para src/{modulo}.py

Cubre:
- Casos de éxito
- Casos de error/excepción
- Casos limite (edge cases)
"""

import pytest
from src.{modulo} import {Clase}

class Test{Clase}:
    """Suite de tests para {Clase}."""
    
    @pytest.fixture
    def instancia(self):
        """Fixture: Crear instancia limpia."""
        return {Clase}()
    
    # Tests organizados por método
```

## 1. Organización de Tests

### Estructura de Carpeta
```
tests/
├── __init__.py
├── conftest.py              # Fixtures compartidas
├── test_motor_juego.py
├── test_jugador.py
├── test_interfaz_usuario.py
├── test_controlador_juego.py
└── test_enums.py
```

### Nombrado de Archivos
```
test_{modulo}.py            # Espeja src/{modulo}.py
```

### Clases de Test
```python
class Test{Clase}:          # Test + Nombre de clase (PascalCase)
    pass

class Test{Clase}Integracion:  # Para tests de integración
    pass
```

### Nombres de Métodos
```python
def test_{funcionalidad}(self):           # Base
def test_{funcionalidad}_caso_exito(self):  # Caso específico
def test_{funcionalidad}_con_entrada_valida(self):
def test_{funcionalidad}_caso_error(self):
def test_{funcionalidad}_excepcion_xyz(self):
```

**Ejemplos Reales**:
```python
def test_determinar_ganador(self):
def test_determinar_ganador_piedra_gana_a_tijera(self):
def test_determinar_ganador_con_entrada_invalida_lanza_error(self):
def test_determinar_ganador_empate(self):
```

---

## 2. Estructura Interno de un Test

Patrón AAA (Arrange-Act-Assert):

```python
def test_determinar_ganador_piedra_gana_a_tijera(self):
    """Verifica que piedra vence a tijera."""
    # ARRANGE: Preparar datos
    opcion1 = Opcion.PIEDRA
    opcion2 = Opcion.TIJERA
    esperado = ResultadoRonda.JUGADOR
    
    # ACT: Ejecutar código
    resultado = MotorJuego.determinar_ganador(opcion1, opcion2)
    
    # ASSERT: Verificar resultado
    assert resultado == esperado
```

---

## 3. Tipos de Tests a Implementar

### A. Tests de Caso de Éxito (Happy Path)

**Propósito**: Verificar funcionamiento normal

```python
def test_determinar_ganador_piedra_gana_a_tijera(self):
    """Piedra vence a tijera - caso de éxito."""
    resultado = MotorJuego.determinar_ganador(
        Opcion.PIEDRA, Opcion.TIJERA
    )
    assert resultado == ResultadoRonda.JUGADOR

def test_determinar_ganador_empate(self):
    """Mismo movimiento resulta en empate."""
    resultado = MotorJuego.determinar_ganador(
        Opcion.PIEDRA, Opcion.PIEDRA
    )
    assert resultado == ResultadoRonda.EMPATE
```

### B. Tests de Casos Límite (Edge Cases)

**Propósito**: Límites, valores extremos, combinaciones especiales

```python
def test_jugador_puntos_inicial_cero(self):
    """Nuevo jugador comienza con 0 puntos."""
    jugador = JugadorHumano()
    assert jugador.puntos == 0

def test_jugador_agregar_multiples_puntos(self):
    """Agregar 100 puntos consecutivos."""
    jugador = JugadorHumano()
    for _ in range(100):
        jugador.agregar_punto()
    assert jugador.puntos == 100
```

### C. Tests de Error/Excepción

**Propósito**: Verificar manejo correcto de errores

```python
def test_obtener_eleccion_jugador_abstracto_lanza_error(self):
    """Instanciar Jugador abstracta lanza TypeError."""
    with pytest.raises(TypeError):
        Jugador("Test")  # No se puede instanciar clase abstracta

def test_opcion_invalida_lanza_error(self):
    """Opción no válida lanza ValueError."""
    with pytest.raises(ValueError):
        Opcion(999)  # 999 no es opción válida
```

---

## 4. Fixtures Comunes (conftest.py)

```python
"""Fixtures compartidas para todos los tests."""
import pytest
from src.motor_juego import MotorJuego
from src.jugador import JugadorHumano, JugadorComputadora

@pytest.fixture
def motor_juego():
    """Motor de juego limpio para cada test."""
    return MotorJuego()

@pytest.fixture
def jugador_humano():
    """Jugador humano limpio."""
    return JugadorHumano()

@pytest.fixture
def jugador_computadora():
    """Jugador computadora limpio."""
    return JugadorComputadora()

@pytest.fixture
def dos_jugadores():
    """Tupla de 2 jugadores."""
    return JugadorHumano(), JugadorComputadora()
```

---

## 5. Cobertura de Tests Esperada

```
Módulo                  | Líneas | Cobertura | Mínimo
src/motor_juego.py      | ~50    | 95%+      | 5 tests
src/jugador.py          | ~80    | 90%+      | 8 tests
src/enums.py            | ~20    | 100%      | 3 tests
src/interfaz_usuario.py | ~60    | 80%       | 5 tests
src/controlador_juego.py| ~40    | 85%       | 4 tests

TOTAL: 25+ tests
```

---

## 6. Aserciones Comunes

```python
# Igualdad
assert resultado == esperado
assert jugador.puntos == 5

# Identidad
assert jugador is not None

# Pertenencia
assert opcion in Opcion

# Tipos
assert isinstance(resultado, ResultadoRonda)

# Comparación
assert motejador.puntos > 0
assert lista_opciones.__len__() == 3

# Excepciones
with pytest.raises(ValueError):
    Jugador()

# Booleanos
assert algo_es_valido
assert not algo_invalido
```

---

## 7. Tests De Integración

**Propósito**: Flujo completo entre módulos

```python
class TestControladorJuegoIntegracion:
    """Tests que prueban flujo completo."""
    
    def test_ronda_completa_humano_vs_computadora(self):
        """Flujo: crear jugadores → jugar ronda → verificar resultado."""
        # ARRANGE
        jugador_h = JugadorHumano()
        jugador_c = JugadorComputadora()
        
        # ACT (simulando entrada del usuario)
        opcion_h = Opcion.PIEDRA
        opcion_c = jugador_c.obtener_eleccion()
        resultado = MotorJuego.determinar_ganador(opcion_h, opcion_c)
        
        # ASSERT
        assert resultado in [
            ResultadoRonda.JUGADOR,
            ResultadoRonda.COMPUTADORA,
            ResultadoRonda.EMPATE
        ]
```

---

## 8. Marcadores (Markers)

Para organizar tests por categoría:

```python
# En conftest.py
def pytest_configure(config):
    config.addinivalue_line("markers", "unit: prueba unitaria")
    config.addinivalue_line("markers", "integration: test de integración")
    config.addinivalue_line("markers", "slow: test lento")

# En tests
@pytest.mark.unit
def test_determinar_ganador(self):
    pass

@pytest.mark.integration
def test_ronda_completa(self):
    pass

# Ejecutar solo unit tests:
# pytest tests/ -m unit
```

---

## 9. Ejecución de Tests

```bash
# Ejecutar todos los tests
pytest tests/ -v

# Ejecutar con cobertura
pytest tests/ --cov=src --cov-report=html

# Ejecutar tests específicos
pytest tests/test_motor_juego.py -v
pytest tests/test_motor_juego.py::TestMotorJuego::test_determinar_ganador -v

# Ejecutar solo unit tests
pytest tests/ -m unit

# Ejecutar y parar en primer fallo
pytest tests/ -x

# Ejecutar mostrando print statements
pytest tests/ -s
```

---

## 10. Checklist para Generar Tests

- [ ] ¿Tiene función/método a testear?
- [ ] ¿He creado archivo `test_{modulo}.py`?
- [ ] ¿Sigo patrón AAA (Arrange-Act-Assert)?
- [ ] ¿Uso nombres descriptivos en métodos?
- [ ] ¿Tengo mínimo 1 test por método público?
- [ ] ¿Incluyo casos de éxito, error y límite?
- [ ] ¿Uso fixtures del `conftest.py`?
- [ ] ¿Tengo >= 25 tests total?
- [ ] ¿Cobertura >= 85%?
- [ ] ¿Los tests son independientes?
- [ ] ¿Pasan todos localmente antes de push?

---

## 11. Ejemplo Completo Real

**Archivo**: `tests/test_motor_juego.py`

```python
"""Tests para src/motor_juego.py"""
import pytest
from src.motor_juego import MotorJuego
from src.enums import Opcion, ResultadoRonda

class TestMotorJuego:
    """Suite de tests para MotorJuego."""
    
    @pytest.fixture
    def motor(self):
        """Fixture: Motor de juego limpio."""
        return MotorJuego()
    
    # --- Tests de Caso de Éxito ---
    
    def test_piedra_gana_a_tijera(self, motor):
        """Piedra vence a tijera."""
        resultado = motor.determinar_ganador(Opcion.PIEDRA, Opcion.TIJERA)
        assert resultado == ResultadoRonda.JUGADOR
    
    def test_papel_gana_a_piedra(self, motor):
        """Papel vence a piedra."""
        resultado = motor.determinar_ganador(Opcion.PAPEL, Opcion.PIEDRA)
        assert resultado == ResultadoRonda.JUGADOR
    
    def test_tijera_gana_a_papel(self, motor):
        """Tijera vence a papel."""
        resultado = motor.determinar_ganador(Opcion.TIJERA, Opcion.PAPEL)
        assert resultado == ResultadoRonda.JUGADOR
    
    # --- Tests de Caso Límite ---
    
    def test_empate_mismo_movimiento(self, motor):
        """Mismo movimiento = empate."""
        resultado = motor.determinar_ganador(Opcion.PIEDRA, Opcion.PIEDRA)
        assert resultado == ResultadoRonda.EMPATE
    
    @pytest.mark.parametrize("opcion", [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA])
    def test_empate_todas_opciones(self, motor, opcion):
        """Empate para cualquier opción idéntica."""
        resultado = motor.determinar_ganador(opcion, opcion)
        assert resultado == ResultadoRonda.EMPATE
    
    # --- Tests de Conversión ---
    
    def test_convertir_opcion_piedra(self, motor):
        """Conversión de PIEDRA a texto."""
        texto = motor.convertir_opcion_a_texto(Opcion.PIEDRA)
        assert texto == "Piedra"
```

---

## Recursos

- [pytest Documentation](https://docs.pytest.org/)
- [Pytest Best Practices](https://docs.pytest.org/en/latest/goodpractices.html)
- [Testing Best Practices](https://testdriven.io/)
