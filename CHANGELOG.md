# CHANGELOG

Todos los cambios notables en este proyecto se documentan en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

### Added
- Documentación arquitectónica de POS offline con SyncQueue (viabilidad únicamente, sin código)
- Análisis de riesgos de concurrencia y casos de borde para sincronización
- Estrategia de UUID4 para operaciones globalmente únicas

### Changed
- (Ningún cambio en versión unreleased aún)

### Deprecated
- (Nada deprecado aún)

### Removed
- (Nada removido aún)

### Fixed
- (Ningún fix en versión unreleased aún)

### Security
- (Nada relacionado a seguridad aún)

---

## [0.1.0] - 2026-03-20

### Added

#### PHASE 1: Refactorización SOLID
- Agregar patrón `ABC` (Abstract Base Class) en `src/jugador.py`
  - Jugador ahora es abstracta con método `obtener_eleccion()` como `@abstractmethod`
  - JugadorHumano y JugadorComputadora heredan correctamente
- Type hints completos en `src/motor_juego.py`
  - Todos los métodos tienen tipo de retorno explícito
  - Todos los parámetros tienen tipo declarado
- Crear `src/dto.py` con `RondaInfo` dataclass
  - Encapsula resultado de ronda con UUID4 (preparación para SyncQueue)
  - Incluye timestamp RFC3339 para auditoría
- Docstrings en formato Google en todos los módulos
  - Estructurados con Descripción, Args, Returns, Examples
- Validación de módulos sin errores de importación

#### PHASE 2: Estructura y Tests
- Crear carpeta `tests/` con infrastructure pytest
  - `conftest.py` con 5 fixtures reutilizables (motor, jugadores, opciones)
  - Fixtures disponibles para todos los tests
- Crear `tests/test_motor_juego.py` con 15 tests parametrizados
  - 3 tests para casos ganadores (piedra>tijera, papel>piedra, tijera>papel)
  - 4 tests para empates (3 específicos + 1 parametrizado para todas las opciones)
  - 3 tests para pérdidas (computadora gana todas)
  - 3 tests para conversiones de opciones a texto
  - 2 tests de propiedades/invariantes (validez de resultados, simetría)
- Crear `tests/test_jugador.py` con 29 tests parametrizados
  - 7 tests para JugadorHumano (creación, puntos, resetting)
  - 7 tests para JugadorComputadora (nunca retorna SALIR)
  - 4 tests para validación de ABC (no se puede instanciar Jugador directa)
  - 6 tests de propiedades (agregación de puntos, simetría)
- Crear `.github/workflows/tests.yml` para GitHub Actions
  - Ejecuta pytest en matrix Python 3.9, 3.10, 3.11
  - Genera reporte de coverage (pytest-cov)
- Crear carpetas `output/` y `archive/`
  - Markers `.gitkeep` para git tracking
  - `archive/README.md` explicando preservación de código histórico
- Mover `piedra_papel_tijera.py` a `archive/` para preservar historial

#### PHASE 3: Git Config y Versioning
- Crear rama `develop` como rama base de trabajo (ya existía desde Phase 1)
- Crear `.github/COMMIT_CONVENTION.md` documentando Conventional Commits
  - Tipos permitidos: feat, fix, refactor, test, docs, chore, ci, style
  - Scope recomendado para claridad de ámbito
  - Ejemplos en español (colombiano)
- Crear `CHANGELOG.md` (este archivo) para tracking de versiones
  - Adhiere a Keep a Changelog y Semantic Versioning

### Changed
- Refactorizar `src/controlador_juego.py`
  - Usar `RondaInfo` DTO en lugar de tuplas anónimas
  - Agregar método helper `_obtener_nombre_ganador()`
- Mejorar docstrings en `src/interfaz_usuario.py`
  - Agregar type hints de retorno (`-> None`)
  - Detallar comportamiento de cada método
- Mejorar docstrings en `src/enums.py`
  - Explicar propósito de cada enum
  - Documentar atributos disponibles

### Fixed
- Resolver test que hacía `input()` dentro de pytest
  - Usar `monkeypatch` fixture para simular entrada de usuario
  - Test `test_subclase_debe_implementar_obtener_eleccion` ahora funciona

### Testing
- **Coverage**: 44/44 tests pasando ✅
- **Latencia**: Todos los tests en 0.66 segundos
- **Frameworks**: pytest v9.0.2, pytest-cov v4.1.0
- **Python versions**: Testeado en 3.11, compatible 3.9+

### Documentation
- `.github/docs/solid-principles.md` — Teoría SOLID completa
- `.github/docs/project-structure.md` — Organización de proyecto
- `.github/docs/version-control.md` — Git workflow (Git Flow)
- `.github/copilot/architecture.md` — Guía de Copilot para generar código
- `.github/copilot/commit-style.md` — Estilo de commits
- `.github/copilot/test-rules.md` — Reglas para tests

### Infrastructure
- GitHub Actions workflow configurado
  - Corre tests en cada push y pull request
  - Matrix testing: Python 3.9, 3.10, 3.11
  - Coverage reports generados automáticamente
- Git setup con mensaje de bienvenida en `.github/copilot-instructions.md`

---

## Versionado

### Cómo se versiona

Este proyecto sigue [Semantic Versioning](https://semver.org/):

```
MAJOR.MINOR.PATCH

- MAJOR: cambios incompatibles (feat rompe interfaz)
- MINOR: características nuevas (feat, pero compatible)
- PATCH: correcciones (fix, docs, refactor no tiene bump)
```

### Cómo crear nuevo release

```bash
# 1. Asegurar rama limpia
git checkout develop
git pull origin develop

# 2. Actualizar CHANGELOG con cambios en Unreleased → vX.Y.Z

# 3. Hacer commit de versionado
git add CHANGELOG.md
git commit -m "chore: bump version a vX.Y.Z"

# 4. Crear tag anotado
git tag -a vX.Y.Z -m "Release vX.Y.Z: descripción"

# 5. Mergear a main si es major.minor
git checkout main
git merge develop
git tag -a vX.Y.Z -m "Release vX.Y.Z: descripción"

# 6. Push de todo
git push origin develop main --tags
```

---

## Historial de Cambios Detallado

### Phase 1 (Refactorización SOLID) — 1 commit

**Commit**: `461fbac`  
**Mensaje**: `refactor(src): SOLID improvements - ABC, type hints, docstrings, DTOs`

**Cambios**:
- `src/jugador.py`: ABC + @abstractmethod
- `src/motor_juego.py`: Docstrings + type hints
- `src/dto.py`: Creación con RondaInfo dataclass
- `src/controlador_juego.py`: Integración con RondaInfo
- Todos los tests pascedores ✅

### Phase 2 (Estructura y Tests) — 1 commit

**Commit**: `ac8323b`  
**Mensaje**: `refactor: reorganizar estructura del proyecto - Fase 2`

**Cambios**:
- `tests/conftest.py`: 5 fixtures centralizadas
- `tests/test_motor_juego.py`: 15 tests parametrizados
- `tests/test_jugador.py`: 29 tests parametrizados
- `.github/workflows/tests.yml`: GitHub Actions
- `archive/piedra_papel_tijera.py`: Preservación de código
- 44 tests pasando, 0 fallos ✅

### Phase 3 (Git Config + Versioning) — TBD

**Commits pendientes**:
- `.github/COMMIT_CONVENTION.md`: Documentación de convención
- `CHANGELOG.md`: Este archivo con v0.1.0

---

## Roadmap Futuro

### v0.2.0 (Próximo minor)
- [ ] Implementar SyncQueue en SQLite (offline-first)
- [ ] UUID4 en RondaInfo + SyncOperation
- [ ] Background sync task

### v1.0.0 (First major)
- [ ] API REST para Bantotal integration
- [ ] Idempotency keys en sync
- [ ] Monitoring dashboard

### Post v1.0.0
- [ ] Mobile frontend (Flutter/React Native)
- [ ] Analytics real-time
- [ ] Backup & disaster recovery

---

## Links Útiles

- [Keep a Changelog](https://keepachangelog.com/)
- [Semantic Versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Git Flow Workflow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow)

---

**Última actualización**: Marzo 20, 2026  
**Mantenedor**: Software Architecture Team  
**Próxima revisión de versión**: TBD
