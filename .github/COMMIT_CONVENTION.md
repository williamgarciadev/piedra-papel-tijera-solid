# Convención de Commits — HolaMundo

**Versión**: 1.0  
**Basado en**: [Conventional Commits](https://www.conventionalcommits.org/)  
**Idioma**: Español

---

## Formato

```
<tipo>(<ámbito>): <descripción>

<cuerpo opcional>

<pie de página opcional>
```

### Tipos Permitidos

| Tipo | Descripción | Ejemplo |
|------|-------------|---------|
| **feat** | Nueva característica | `feat(motor): agregar validación de opciones` |
| **fix** | Corrección de bug | `fix(jugador): prevenir puntos negativos` |
| **refactor** | Cambio de código sin fix ni feature | `refactor(src): mejorar type hints` |
| **test** | Agregar o actualizar tests | `test(motor): agregar casos de empate` |
| **docs** | Cambios en documentación | `docs: agregar README` |
| **chore** | Cambios en build, deps, config | `chore: actualizar pytest a v9.1` |
| **ci** | Cambios en CI/CD | `ci: agregar GitHub Actions workflow` |
| **style** | Formateo de código (sin lógica) | `style: arreglar indentación` |

### Ámbito (Scope)

El **scope** es opcional pero recomendado. Refiere a la parte del proyecto afectada:

```
Valid scopes:
  - src         (código fuente general)
  - motor       (src/motor_juego.py)
  - jugador     (src/jugador.py)
  - dto         (src/dto.py)
  - ui          (src/interfaz_usuario.py)
  - tests       (carpeta tests/)
  - docs        (documentación)
  - workflows   (.github/workflows/)
```

### Descripción

- **Imperativa**: "agregar", "mejorar", "corregir" (NO "agregado", "mejoró")
- **Sin mayúscula inicial**: `agregar...` (NO `Agregar...`)
- **Sin punto final**: `feat: agregar UUID` (NO `feat: agregar UUID.`)
- **Máximo 50 caracteres** recomendado
- **En español** (colombiano natural)

---

## Ejemplos Correctos ✅

```bash
# Simple feature
feat(motor): agregar lógica de empate parametrizado

# Bug fix
fix(jugador): resolver error de puntos negativos

# Refactoring
refactor(src): mejorar type hints en todos los módulos

# Test
test(motor): agregar 15 tests para casos ganadores

# Documentación
docs: crear arquitectura de POS offline

# Chore
chore(deps): actualizar pytest a v9.1.0

# CI/CD
ci: agregar GitHub Actions workflow para tests
```

---

## Cuerpo (Opcional)

Si el commit es complejo, agregue un cuerpo explicativo:

```
feat(dto): agregar SyncOperation para offline-first

- Implementar SyncOperation con operation_id UUID4
- Agregar SyncOperationType enum
- Integrar con ControladorJuego._registrar_operacion()
- Actualizar tests para nuevos DTOs

Esto permite que operaciones se encolen localmente
cuando no hay connextividad a Bantotal.
```

**Formato del cuerpo**:
- Separar del título con línea en blanco
- Usar bullets (`-`) o numeración
- Máximo 72 caracteres por línea
- Explicar **POR QUÉ**, no **QUÉ** (el código muestra qué)

---

## Pie de Página (Opcional)

Para referenciar issues o breaking changes:

```
feat(motor): agregar validación de opciones

Implementa validación estricta de Opcion enum.

Closes #45
Refs #12, #34

BREAKING CHANGE: Jugador.obtener_eleccion() ahora lanza
ValueError si la opción no es válida (antes retornaba None)
```

---

## Palabras Clave de Cierre

Use estas palabras clave en pie de página para cerrar automáticamente issues en GitHub:

```
Closes #123         → Cierra issue 123 (igual a 'Fixes', 'Resolves')
Refs #45            → Referencia issue 45 (sin cerrar)
Relates to #67      → Loosely relacionado
```

---

## Reglas Obligatorias

| Regla | Obligatorio | Ejemplo |
|-------|-----------|---------|
| Tipo válido | ✅ SÍ | `feat`, `fix`, `refactor` |
| Descripción | ✅ SÍ | `agregar tests parametrizados` |
| Ámbito | ⚠️ Recomendado | `(motor)`, `(tests)` |
| Cuerpo | ❌ No | Sólo si es complejo |
| Pie de página | ❌ No | Sólo si hay breaking changes |
| Mayúscula inicial | ❌ NO | `agregar...` no `Agregar...` |
| Punto final | ❌ NO | `agregar UUID` no `agregar UUID.` |
| Idioma español | ✅ SÍ | `agregar` no `add` |

---

## Cómo Hacer Commit

```bash
# ✅ CORRECTO
git commit -m "feat(motor): agregar validación de opciones"

# ✅ CORRECTO con descripción
git commit -m "feat(motor): agregar validación de opciones

- Validar que Opcion esté en [PIEDRA, PAPEL, TIJERA]
- Lanzar ValueError si es inválida
- Agregar 5 tests de validación"

# ❌ INCORRECTO
git commit -m "Agregada la validación"

# ❌ INCORRECTO
git commit -m "feat: add validation"

# ❌ INCORRECTO
git commit -m "feat(motor): agregar validación."
```

---

## Impacto en Versionado (SemVer)

Los commits siguen [Semantic Versioning](https://semver.org/):

```
MAJOR.MINOR.PATCH  (ej: v1.2.3)

- BREAKING CHANGE (en pie de página) → MAJOR++
- feat → MINOR++
- fix → PATCH++
- refactor, test, docs, chore → sin cambio de versión
```

**Ejemplo**:
```
v0.1.0 (inicial)
├─ feat → v0.2.0
├─ feat → v0.3.0
├─ fix  → v0.3.1
└─ BREAKING CHANGE → v1.0.0
```

---

## Beneficios

✅ **Historial legible** — Entender qué cambió y por qué  
✅ **Generar CHANGELOG automático** — De commits a versión  
✅ **Versionado semántico** — Automatizar bumps  
✅ **Bisect en git** — Encontrar qué commit rompió algo  
✅ **Team alignment** — Todo el mundo sigue el mismo patrón

---

## Verificación (CI/CD)

En `.github/workflows/tests.yml` se agregarán checks:

```yaml
- name: Validate commit messages
  run: |
    # Validar que commit siga conventional commits
    pip install commitizen
    cz check --last-rev origin/main
```

**Si un commit no es válido**: CI falla, no se puede mergear.

---

## Preguntas Frecuentes

**Q**: ¿Puedo escribir el título en inglés?  
**A**: No. Este proyecto usa español (colombiano) en todos lados.

**Q**: ¿El cuerpo también debe ser español?  
**A**: Sí, mantener consistencia de idioma.

**Q**: ¿Qué pasa si me equivoco en el commit?  
**A**: `git commit --amend` para reescribir, o `git reset --soft HEAD~1` para deshacer.

**Q**: ¿Es obligatorio el scope?  
**A**: Recomendado pero no obligatorio. Un commit sin scope es válido.

**Q**: ¿Puedo hacer merge sin seguir la convención?  
**A**: No. CI rechazará commits inválidos. (Se configurará en próxima release)

---

## Referencias

- [Conventional Commits](https://www.conventionalcommits.org/)
- [Semantic Versioning](https://semver.org/)
- [Commitizen](https://commitizen-tools.github.io/commitizen/) — Herramienta para validar commits
- [Keep a Changelog](https://keepachangelog.com/) — Formato de CHANGELOG

---

**Última actualización**: Marzo 2026  
**Próxima revisión**: Después de v1.0.0
