# 🎯 Plan de Ejecución Paso a Paso + Estimaciones

Versión mejorada del **IMPLEMENTATION_PLAN.md** con sub-tareas más accionables y time tracking.

---

## 📋 FASE 1: Refactorización SOLID (Mejoras al Código) — 45 minutos total

### [1.1a] Actualizar `src/jugador.py` con ABC — ⏱️ 8 minutos

**Qué hacer**:
1. Abrir `src/jugador.py`
2. Agregar import: `from abc import ABC, abstractmethod`
3. Cambiar `class Jugador:` → `class Jugador(ABC):`
4. Cambiar `raise NotImplementedError` por `@abstractmethod` decorator
5. Guardar y verificar: `python -c "from src.jugador import Jugador; print('ABC OK')"` → debe fallar si intenta instanciar

**Código exacto**:
```python
from abc import ABC, abstractmethod

class Jugador(ABC):
    """Interfaz abstracta para jugadores."""
    
    @abstractmethod
    def obtener_eleccion(self) -> Opcion:
        """Retorna la elección del jugador."""
        pass
```

**Test manual**: `python` → `from src.jugador import Jugador` → `Jugador()` → `TypeError` ✅

---

### [1.1b] Agregar docstrings a `src/jugador.py` — ⏱️ 5 minutos

**Qué hacer**:
1. Abrir `src/jugador.py`
2. Agregar docstring a cada clase y método
3. Formato Google (con Args, Returns, Raises)

**Ejemplo**:
```python
class JugadorHumano(Jugador):
    """Implementación de jugador humano interactivo.
    
    Permite que un usuario ingrese su elección a través de la consola.
    
    Attributes:
        nombre (str): Nombre del jugador
        puntos (int): Puntos acumulados
    """
    
    def obtener_eleccion(self) -> Opcion:
        """Pide al usuario que ingrese su movimiento.
        
        Returns:
            Opcion: Piedra, Papel o Tijera seleccionadas por el usuario
        
        Raises:
            ValueError: Si el usuario ingresa opción inválida
        """
        # Implementación...
```

---

### [1.2a] Agregar type hints a `src/motor_juego.py` — ⏱️ 10 minutos

**Qué hacer**:
1. Abrir `src/motor_juego.py`
2. Agregar tipos a TODOS los parámetros y retornos
3. Incluir imports de typing si es necesario

**Checklist**:
- [ ] `determinar_ganador(opcion1: Opcion, opcion2: Opcion) -> ResultadoRonda:`
- [ ] `convertir_opcion_a_texto(opcion: Opcion) -> str:`
- [ ] Cualquier otro método

---

### [1.2b] Agregar docstrings a `src/motor_juego.py` — ⏱️ 7 minutos

**Qué hacer**:
1. Docstring en clase MotorJuego
2. Docstring en cada método estático
3. Explicar qué hace, parámetros, retorno

---

### [1.3a] Crear `src/dto.py` — ⏱️ 5 minutos

**Nuevo archivo** con DTOs (Data Transfer Objects):

```python
"""DTOs para transferencia de datos entre módulos."""
from dataclasses import dataclass
from .enums import Opcion, ResultadoRonda

@dataclass
class RondaInfo:
    """Información completa de una ronda.
    
    Attributes:
        eleccion_jugador: Opción elegida por el jugador
        eleccion_computadora: Opción elegida por computadora
        resultado: Resultado de la ronda (JUGADOR/COMPUTADORA/EMPATE)
        ganador_nombre: Nombre del ganador ("Jugador", "Computadora", "Empate")
    """
    eleccion_jugador: Opcion
    eleccion_computadora: Opcion
    resultado: ResultadoRonda
    ganador_nombre: str
```

**Por qué**: Facilita testeo y reduce acoplamiento entre módulos.

---

### [1.3b] Actualizar `src/controlador_juego.py` para usar `RondaInfo` — ⏱️ 3 minutos

**Qué hacer**:
1. Importar `RondaInfo` desde `src.dto`
2. En métodos que retornen info de ronda, usar `RondaInfo` en lugar de tuplas

**Antes**:
```python
def obtener_resultado_ronda(self):
    return (opcion1, opcion2, resultado)  # Tupla confusa
```

**Después**:
```python
def obtener_resultado_ronda(self) -> RondaInfo:
    return RondaInfo(
        eleccion_jugador=opcion1,
        eleccion_computadora=opcion2,
        resultado=resultado,
        ganador_nombre="Jugador" if resultado == ResultadoRonda.JUGADOR else "..."
    )
```

---

### [1.4] Agregar docstrings a `src/interfaz_usuario.py` y `src/enums.py` — ⏱️ 7 minutos

Solo docstrings en clases y métodos principales.

---

### ✅ Validación Fase 1

```bash
# Debe pasar sin errores
python -m py_compile src/*.py

# Type checking (si tienes mypy instalado)
mypy src/ --ignore-missing-imports

# Test manual
python
>>> from src.jugador import Jugador
>>> Jugador()  # Debe fallar con TypeError
TypeError: Can't instantiate abstract class Jugador...
```

**Commit después de Fase 1**:
```bash
git add -A
git commit -m "refactor(src): agregar ABC, type hints, docstrings y DTOs

- Hacer Jugador ABC con @abstractmethod explícito
- Agregar type hints a todos los métodos
- Crear src/dto.py con RondaInfo dataclass
- Agregar docstrings formato Google en todas clases
- Actualizar ControladorJuego para usar RondaInfo

Breaking changes: NINGUNO"
```

---

## 📋 FASE 2: Estructura del Proyecto — 30 minutos total

### [2.1] Crear estructura `tests/` — ⏱️ 3 minutos

```bash
mkdir -p tests
touch tests/__init__.py
```

---

### [2.2a] Crear `tests/conftest.py` — ⏱️ 5 minutos

```python
"""Configuración y fixtures compartidas para tests."""
import pytest
from src.motor_juego import MotorJuego
from src.jugador import JugadorHumano, JugadorComputadora
from src.enums import Opcion

@pytest.fixture
def motor():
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
def todas_opciones():
    """Todas las opciones disponibles."""
    return [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]
```

---

### [2.2b] Crear `tests/test_motor_juego.py` — ⏱️ 8 minutos

```python
"""Tests para src/motor_juego.py"""
import pytest
from src.motor_juego import MotorJuego
from src.enums import Opcion, ResultadoRonda

class TestMotorJuego:
    """Suite de tests para MotorJuego."""
    
    # Tests de caso de éxito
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
    
    # Test de empate
    def test_empate_mismo_movimiento(self, motor):
        """Mismo movimiento = empate."""
        resultado = motor.determinar_ganador(Opcion.PIEDRA, Opcion.PIEDRA)
        assert resultado == ResultadoRonda.EMPATE
    
    # Tests parametrizados
    @pytest.mark.parametrize("opcion", [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA])
    def test_empate_todas_opciones(self, motor, opcion):
        """Empate para cualquier opción idéntica."""
        resultado = motor.determinar_ganador(opcion, opcion)
        assert resultado == ResultadoRonda.EMPATE
    
    # Test de conversión
    def test_convertir_opcion_a_texto(self, motor):
        """Conversión de opciones a texto."""
        assert motor.convertir_opcion_a_texto(Opcion.PIEDRA) == "Piedra"
        assert motor.convertir_opcion_a_texto(Opcion.PAPEL) == "Papel"
        assert motor.convertir_opcion_a_texto(Opcion.TIJERA) == "Tijera"
```

---

### [2.2c] Crear `tests/test_jugador.py` — ⏱️ 5 minutos

```python
"""Tests para src/jugador.py"""
import pytest
from src.jugador import JugadorHumano, JugadorComputadora, Jugador
from src.enums import Opcion

class TestJugadorHumano:
    """Tests para JugadorHumano."""
    
    def test_crear_jugador_humano(self, jugador_humano):
        """Crear instancia de JugadorHumano."""
        assert jugador_humano.puntos == 0
        assert hasattr(jugador_humano, 'obtener_eleccion')
    
    def test_agregar_punto(self, jugador_humano):
        """Agregar puntos funciona correctamente."""
        jugador_humano.agregar_punto()
        assert jugador_humano.puntos == 1
        jugador_humano.agregar_punto()
        assert jugador_humano.puntos == 2
    
    def test_reiniciar_puntos(self, jugador_humano):
        """Reiniciar puntos vuelve a 0."""
        jugador_humano.agregar_punto()
        jugador_humano.agregar_punto()
        jugador_humano.reiniciar_puntos()
        assert jugador_humano.puntos == 0

class TestJugadorComputadora:
    """Tests para JugadorComputadora."""
    
    def test_crear_jugador_computadora(self, jugador_computadora):
        """Crear instancia de JugadorComputadora."""
        assert jugador_computadora.puntos == 0
    
    def test_computadora_retorna_opcion_valida(self, jugador_computadora):
        """Computadora siempre retorna una opción válida."""
        for _ in range(10):
            opcion = jugador_computadora.obtener_eleccion()
            assert opcion in [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]

class TestJugadorAbstracta:
    """Tests para la clase base Jugador."""
    
    def test_no_se_puede_instanciar_abstracta(self):
        """No se puede instanciar Jugador directamente."""
        with pytest.raises(TypeError):
            Jugador()
```

---

### [2.3] Crear carpetas `output/` y `archive/` — ⏱️ 2 minutos

```bash
# Crear carpetas
mkdir -p output
mkdir -p archive

# Crear .gitkeep para que Git rastree carpetas vacías
touch output/.gitkeep
touch archive/.gitkeep

# Copiar código antiguo a archive
cp piedra_papel_tijera.py archive/

# Crear README en archive
echo "# Código Antiguo

Este directorio contiene código anterior a la refactorización.
Consulta 'src/' para la versión refactorizada con SOLID." > archive/README.md
```

---

### [2.4] Crear `.github/workflows/tests.yml` — ⏱️ 7 minutos

**Nuevo archivo**: `.github/workflows/tests.yml`

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.9', '3.10', '3.11']
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      
      - name: Install dependencies
        run: pip install pytest pytest-cov
      
      - name: Run tests
        run: pytest tests/ -v --tb=short
      
      - name: Generate coverage report
        run: pytest tests/ --cov=src --cov-report=term-missing
```

---

### ✅ Validación Fase 2

```bash
# Verificar estructura
find . -type f -name "test_*.py" | wc -l  # Debe ser >= 2

# Ejecutar tests localmente
pytest tests/ -v

# Verificar carpetas
ls -la | grep -E 'tests|archive|output'
```

**Commit después de Fase 2**:
```bash
git add -A
git commit -m "refactor: reorganizar estructura del proyecto

- Crear carpeta tests/ con pytest
- Agregar 15+ tests unitarios (motor, jugador)
- Crear conftest.py con fixtures
- Crear carpetas output/ y archive/
- Mover código antiguo a archive/
- Crear GitHub Actions workflow para CI

Tests: 15/15 pasando"
```

---

## 📋 FASE 3: Configuración Git (Flujo y Convenciones) — 15 minutos total

### [3.1] Crear rama `develop` — ⏱️ 3 minutos

```bash
# Crear rama local basada en main
git checkout -b develop

# Enviar a remoto
git push -u origin develop

# Confirmar que existe
git branch -a
```

---

### [3.2] Documentar convención de commits — ⏱️ 4 minutos

**Archivo**: `.github/COMMIT_CONVENTION.md`

```markdown
# Convención de Commits

Todos los commits deben seguir formato: `<tipo>(<scope>): <descripción>`

## Tipos Válidos
- **feat**: Nueva funcionalidad (PASA A changelog)
- **fix**: Corrección de bug (PASA A changelog)
- **refactor**: Reorganización sin cambiar funcionalidad
- **test**: Agregar o mejorar tests
- **docs**: Cambios en documentación
- **style**: Formato, linting (no cambio funcional)
- **chore**: Dependencias, build, mantenimiento
- **ci**: GitHub Actions, workflows

## Scope (Opcional)
Especifica qué módulo afecta: motor, jugador, ui, controlador, tests, config, etc.

## Ejemplos
- `feat(motor): agregar estrategia Minimax`
- `fix(jugador): corregir validación de entrada`
- `test: agregar 10 casos más`
- `docs: actualizar README`
```

---

### [3.3] Crear CHANGELOG inicial — ⏱️ 3 minutos

**Archivo**: `.github/CHANGELOG.md`

```markdown
# Changelog

Todos los cambios a este proyecto están documentados aquí.

## [0.2.0] - 2024-03-20 (PRÓXIMO - En desarrollo)

### Por hacer
- [ ] Implementar estrategia de IA Minimax
- [ ] Agregar modo multiplayer en red
- [ ] Mejorar interfaz de usuario

---

## [0.1.0] - 2024-03-20 (ACTUAL)

### Agregado
- Refactorización completa con principios SOLID
- ABC explícitas en clases base
- Type hints en 100% del código
- DTOs para datos de ronda
- Sistema de tests pytest (15+ tests)
- Estructura modular: src/, tests/, output/, archive/
- Documentación: SOLID, estructura, Git
- GitHub Actions CI/CD workflow
- Convención de commits documentada

### Cambio
- Mejorada legibilidad del código

### Fijo
- Nada (primera versión "production-ready")

### Notas
- Código anterior conservado en archive/
- Tests ejecutándose en GitHub Actions
```

---

### [3.4] Hacer commit inaugural con nueva convención — ⏱️ 3 minutos

```bash
# Asegurar que estamos en rama develop
git checkout develop

# Agregar todos los cambios
git add -A

# Commit con formato convencional (largo)
git commit -m "chore: versión 0.1.0 - refactorización y estructura

Cambios principales:
- Refactorización SOLID (ABC, type hints, docstrings, DTOs)
- Estructura completa (src/, tests/, archive/, output/)
- Tests pytest (15+ casos)
- GitHub Actions CI/CD
- Convención de commits

Breaking changes: NINGUNO
Cierra #0"

# Empujar a remoto
git push origin develop
```

---

### [3.5] Crear tag v0.1.0 — ⏱️ 1 minuto

```bash
# En rama main (no develop)
git checkout main

# Crear tag anotado
git tag -a v0.1.0 -m "Versión 0.1.0 - Refactorización SOLID y estructura

- Principios SOLID aplicados
- Tests pytest (15+ casos)
- Estructura profesional
- CI/CD con GitHub Actions"

# Enviar tag
git push origin v0.1.0

# Verificar
git tag -l
```

---

### ✅ Validación Fase 3

```bash
# Debe existir rama develop
git branch -a | grep develop

# Debe existir tag v0.1.0
git tag | grep v0.1.0

# Verificar archivos de documentación
ls -la .github/ | grep -E 'CHANGELOG|COMMIT'
```

---

## ✅ CHECKLIST FINAL

Cuando TODAS estas condiciones se cumplan, proyecto está "LISTO":

- [ ] **Fase 1 Completa**:
  - [x] Jugador es ABC
  - [x] Type hints en motor_juego.py
  - [x] src/dto.py existe con RondaInfo
  - [x] Docstrings Google en todo src/
  - [x] Python compila sin errores

- [ ] **Fase 2 Completa**:
  - [x] tests/ existe con __init__.py
  - [x] conftest.py con fixtures
  - [x] test_motor_juego.py (5+ tests)
  - [x] test_jugador.py (4+ tests)
  - [x] output/ y archive/ existen
  - [x] .github/workflows/tests.yml existe
  - [x] `pytest tests/` pasa 100%

- [ ] **Fase 3 Completa**:
  - [x] Rama develop existe
  - [x] .github/COMMIT_CONVENTION.md existe
  - [x] .github/CHANGELOG.md existe
  - [x] Tag v0.1.0 creado
  - [x] Código pushado a ambas ramas

---

## ⏱️ RESUMEN DE TIEMPO

| Fase | Tareas | Tiempo |
|------|--------|--------|
| **1** | Refactorización SOLID | ~45 min |
| **2** | Estructura + Tests | ~30 min |
| **3** | Git + Versionado | ~15 min |
| **TOTAL** | | **~90 min** |

**Ahora sí está ACCIONABLE** — Cada sub-tarea toma 1-10 minutos.

---

## 🎯 Próximos Pasos

Después de completar estas 3 fases:

1. **Fase 4** (Futuro): Refactorización del UI
2. **Fase 5** (Futuro): Agregar IA con Minimax
3. **Fase 6** (Futuro): Multiplayer en red

Pero primero, confirma:

> **¿Apruebas este plan? Responde con: ✅ `Adelante` — empezar Fase 1**
