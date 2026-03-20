# 🚀 Plan de Trabajo: Refactorización + Estructura + Git

## 📝 Resumen Ejecutivo

Trabajo integral en **3 fases** para:
1. **Refactorizar código** aplicando SOLID más rigorosamente
2. **Reorganizar estructura** del proyecto completamente
3. **Configurar Git** con convenciones profesionales

**Duración estimada**: 4-6 horas (3-4 tareas menores cada fase)  
**Riesgo**: Bajo (cambios incrementales, no destructivos)

---

## 🎯 Alcance

### ✅ LO QUE HAREMOS:

#### Fase 1: Refactorización SOLID (Mejoras al código existente)
```
- [ ] 1.1: Agregar Abstract Base Classes (ABC) explícitas
- [ ] 1.2: Mejorar type hints en todas las funciones
- [ ] 1.3: Simplificar lógica: extraer clases DTOs
- [ ] 1.4: Agregar docstrings en formato Google
```

**Cambios**: ~50 líneas modificadas en `src/`  
**Archivos afectados**: 5 archivos  
**Breaking changes**: NINGUNO (100% compatible)

#### Fase 2: Reorganizar Estructura (Carpetas y organización)
```
- [ ] 2.1: Crear carpeta tests/ con __init__.py
- [ ] 2.2: Crear tests básicos (test_motor_juego.py)
- [ ] 2.3: Crear carpeta output/ para artefactos
- [ ] 2.4: Crear .github/workflows/ para CI (GitHub Actions)
- [ ] 2.5: Mover piedra_papel_tijera.py a archive/
```

**Nueva estructura**:
```
HolaMundo/
├── main.py                    # ✅ Entrada
├── requirements.txt           # ✅ Deps
├── README.md                  # ✅ Docs
├── .github/
│   ├── copilot-instructions.md
│   ├── docs/
│   │   ├── solid-principles.md ✅ Creado
│   │   ├── project-structure.md ✅ Creado
│   │   └── version-control.md ✅ Creado
│   └── workflows/             # 🆕 CI/CD
├── src/                       # ✅ Código
│   ├── __init__.py
│   ├── enums.py
│   ├── jugador.py
│   ├── motor_juego.py
│   ├── interfaz_usuario.py
│   └── controlador_juego.py
├── tests/                     # 🆕 Tests
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_motor_juego.py
│   └── test_jugador.py
├── output/                    # 🆕 Artefactos
│   └── .gitkeep
├── archive/                   # 🆕 Código antiguo
│   └── piedra_papel_tijera.py
└── tasks/
    ├── todo.md (actualizado)
    └── REFACTORING_ROADMAP.md # 🆕 Plan futuro
```

#### Fase 3: Configurar Git (Flujo y convenciones)
```
- [ ] 3.1: Crear rama develop desde main
- [ ] 3.2: Crear .github/COMMIT_CONVENTION.md
- [ ] 3.3: Hacer commit inicial con convención
- [ ] 3.4: Agregar tags de versión (v0.1.0, v0.2.0)
- [ ] 3.5: Documentar changelog en .github/CHANGELOG.md
```

**Commits a hacer** (orden):
```
1. feat: agregar SOLID improvements (refactorización)
2. refactor: reorganizar estructura del proyecto
3. test: agregar tests unitarios básicos
4. docs: completar documentación de Git y estructura
5. chore: crear rama develop y tags de versión
```

---

## 📋 Tareas Detalladas (Fase 1)

### 1.1: Agregar ABC (Abstract Base Classes)

**Archivo**: `src/jugador.py`

**Cambio**:
```python
# Antes
class Jugador:
    def obtener_eleccion(self) -> Opcion:
        raise NotImplementedError("Debe implementarse en la subclase")

# Después
from abc import ABC, abstractmethod

class Jugador(ABC):
    """Interfaz abstracta para jugadores."""
    
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.puntos = 0
    
    @abstractmethod
    def obtener_eleccion(self) -> Opcion:
        """Retorna la elección del jugador en esta ronda."""
        pass
```

**Beneficio**: Type checker (`mypy`) valida correctamente; evita instanciar clase abstracta

### 1.2: Mejorar Type Hints

**Archivo**: `src/motor_juego.py`

**Cambio**:
```python
# Antes
def determinar_ganador(eleccion_jugador, eleccion_computadora):
    ...

# Después
from typing import Tuple

def determinar_ganador(
    eleccion_jugador: Opcion, 
    eleccion_computadora: Opcion
) -> ResultadoRonda:
    """
    Determina el ganador comparando dos opciones.
    
    Args:
        eleccion_jugador: Opción del jugador
        eleccion_computadora: Opción de la computadora
    
    Returns:
        ResultadoRonda: Resultado de la ronda
    
    Raises:
        None (nunca falla)
    """
    ...
```

### 1.3: Extraer DTOs (Data Transfer Objects)

**Nuevo archivo**: `src/dto.py`

```python
"""DTOs para transferencia de datos entre módulos."""
from dataclasses import dataclass
from .enums import Opcion, ResultadoRonda

@dataclass
class RondaInfo:
    """Información de una ronda del juego."""
    eleccion_jugador: Opcion
    eleccion_computadora: Opcion
    resultado: ResultadoRonda
    ganador_nombre: str
```

**Beneficio**: Reduce coupling; facilita testeo

### 1.4: Agregar Docstrings

Aplicar formato Google docstring en todas las clases y métodos.

---

## 📋 Tareas Detalladas (Fase 2)

### 2.1 & 2.2: Crear `tests/` con Tests Básicos

**Archivos a crear**:
```
tests/
├── __init__.py
├── conftest.py               # Fixtures compartidas
├── test_motor_juego.py       # Tests del motor
└── test_jugador.py           # Tests de jugadores
```

**Ejemplo** (`test_motor_juego.py`):
```python
"""Tests para src/motor_juego.py"""
import pytest
from src.motor_juego import MotorJuego
from src.enums import Opcion, ResultadoRonda

class TestMotorJuego:
    
    def test_piedra_gana_a_tijera(self):
        """Verifica que piedra vence a tijera."""
        resultado = MotorJuego.determinar_ganador(
            Opcion.PIEDRA, 
            Opcion.TIJERA
        )
        assert resultado == ResultadoRonda.JUGADOR
    
    def test_empate_con_mismo_movimiento(self):
        """Verifica empate cuando ambos eligen igual."""
        resultado = MotorJuego.determinar_ganador(
            Opcion.PIEDRA,
            Opcion.PIEDRA
        )
        assert resultado == ResultadoRonda.EMPATE
```

### 2.3: Crear `output/` y `archive/`

```bash
mkdir output/
touch output/.gitkeep    # Para que Git rastree la carpeta vacía

mkdir archive/
mv piedra_papel_tijera.py archive/
echo "# Código antiguo - ver versión refactorizada en src/" > archive/README.md
```

### 2.4: Crear GitHub Actions Workflow

**Archivo**: `.github/workflows/tests.yml`

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Run tests
        run: pytest tests/ -v
      
      - name: Run linter
        run: pylint src/ --disable=C0111
```

---

## 📋 Tareas Detalladas (Fase 3)

### 3.1: Crear Rama `develop`

```bash
git checkout -b develop
git push origin develop
```

Cambiar protección de rama en GitHub:
- `main` → requiere PR + 1 aprobación
- `develop` → requiere PR + 1 aprobación

### 3.2: Documentar Convenciones de Commits

**Archivo**: `.github/COMMIT_CONVENTION.md`

```markdown
# Convención de Commits

Formato: `<tipo>(<scope>): <descripción>`

## Tipos Válidos
- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `refactor`: Reorganización sin cambiar funcionalidad
- `test`: Agregar tests
- `docs`: Cambios en documentación
- `chore`: Cambios de dependencias, build, etc.

## Ejemplos en este proyecto
- `feat(motor): agregar nueva estrategia de IA`
- `fix(jugador): corregir entrada inválida`
- `test: agregar 10 casos de prueba`
- `refactor(jugador): extraer lógica de validación`
```

### 3.3: Primer Commit con Convención

```bash
git add -A
git commit -m "feat: refactorización completa aplicando SOLID

- Agregar ABC explícitas en src/jugador.py
- Mejorar type hints en todos los módulos
- Extraer DTOs para datos de ronda
- Crear carpeta tests/ con pytest básico
- Reorganizar estructura: archive/, output/, .github/
- Crear GitHub Actions workflow para CI

Relacionado: #0"
```

### 3.4: Tags de Versión

```bash
git tag -a v0.1.0 -m "Versión inicial - Refactorización SOLID"
git push origin v0.1.0
```

### 3.5: Crear CHANGELOG

**Archivo**: `.github/CHANGELOG.md`

```markdown
# Changelog

Todos los cambios notables a este proyecto están documentados en este archivo.

## [0.1.0] - 2024-03-20

### Agregado
- Refactorización completa con principios SOLID
- Sistema de tests con pytest
- Estructura modular: src/, tests/, output/
- Documentación de guías en .github/docs/
- GitHub Actions CI/CD workflow
- Convenciones de commits documentadas

### Cambios
- Mejora de type hints
- DTOs para datos de ronda
- ABC explícitas en clases base

### Notas
- Primera versión "production-ready"
- Código anterior conservado en archive/
```

---

## 🔄 Flujo de Ejecución Recomendado

```
1️⃣  Fase 1: Refactorización SOLID
    ├─ 1.1: ABC
    ├─ 1.2: Type hints
    ├─ 1.3: DTOs
    └─ 1.4: Docstrings
    📊 Resultado: Código mejorado

2️⃣  Fase 2: Estructura
    ├─ 2.1/2.2: Tests
    ├─ 2.3: archive/ + output/
    ├─ 2.4: GitHub Actions
    └─ Resultado: Estructura completa

3️⃣  Fase 3: Git
    ├─ 3.1: Rama develop
    ├─ 3.2: Documentación commits
    ├─ 3.3: Primer commit
    ├─ 3.4: Tags v0.1.0
    └─ 3.5: CHANGELOG
    ✅ Resultado: Proyecto profesional
```

---

## ⚠️ Posibles Riesgos y Mitigación

| Riesgo | Mitigation |
|--------|-----------|
| **Code break** | Todo es backward-compatible |
| **Tests fallan** | Los primeros tests son simples (validación) |
| **Conflictos Git** | Rama develop separada; sin merge conflicts |
| **Perder código antiguo** | Guardado en `archive/` |

---

## ✅ Definición de "Listo"

Cuando todas estas condiciones se cumplan:

- [ ] `src/` tiene ABC, type hints, DTOs, docstrings
- [ ] `tests/` tiene 10+ pruebas unitarias (pytest)
- [ ] Carpetas `archive/`, `output/`, `.gitkeep` creadas
- [ ] `.github/workflows/tests.yml` existe y funciona
- [ ] `develop` rama creada en GitHub
- [ ] Commits siguen convención `feat/fix/refactor/test`
- [ ] Tags `v0.1.0` creado y pusheado
- [ ] `.github/CHANGELOG.md` actualizado
- [ ] `.github/COMMIT_CONVENTION.md` documenta estándares
- [ ] `README.md` actualizado con info de estructura

---

## ❓ Preguntas Antes de Empezar

1. ¿Quieres pytest como framework de testing, o prefieres unittest?
2. ¿Debo crear GitHub Actions workflow, o solo preparar el archivo?
3. ¿Branch `develop` debe estar protegida igual que `main`?
4. ¿Quieres que guarde código viejo en `archive/` o simplemente lo elimine?

---

## 📌 Notas Adicionales

- El archivo `.gitignore` ya está bien configured
- El `README.md` puede actualizarse después
- No requiere instalar nuevas dependencias
- Los cambios son 100% locales hasta hacer push

---

**¿Apruebas este plan? Responde con:**
- ✅ `Adelante` — empezar Fase 1
- 🤔 `Espera` — necesito aclaraciones (dime cuáles)
- ❌ `No` — cambiar estrategia (dime cómo)
