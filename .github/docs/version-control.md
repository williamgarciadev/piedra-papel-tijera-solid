# 🔄 Gestión de Versiones

Una guía completa para flujos de trabajo con Git, convenciones de commits, ramas y releases.

## 📋 Tabla de Contenidos

1. [Introducción a Git](#introducción-a-git)
2. [Flujo de Trabajo (Git Flow)](#flujo-de-trabajo-git-flow)
3. [Convenciones de Commits](#convenciones-de-commits)
4. [Gestión de Ramas](#gestión-de-ramas)
5. [Resolución de Conflictos](#resolución-de-conflictos)
6. [Versionado Semántico](#versionado-semántico)
7. [Releases y Tags](#releases-y-tags)
8. [Mejores Prácticas](#mejores-prácticas)
9. [Comandos Esenciales](#comandos-esenciales)

---

## Introducción a Git

### ¿Qué es Git?

Git es un **sistema de control de versiones distribuido** que permite:
- Rastrear cambios en el código
- Colaborar con otros desarrolladores
- Mantener un histórico completo del proyecto
- Revertir cambios si es necesario
- Trabajar en ramas paralelas

### ¿Por qué versionar?

✅ **Beneficios**:
- **Historial**: Saber quién hizo qué y cuándo
- **Colaboración**: Múltiples desarrolladores sin conflictos
- **Respaldo**: Código almacenado en repositorio remoto
- **Reversión**: Deshacer cambios problemáticos
- **Auditoría**: Trazabilidad completa para compliance

---

## Flujo de Trabajo (Git Flow)

### Estructura de Ramas

```
┌─────────────────────────────────────────────┐
│         main (Producción)                   │
│     (Solo cambios aprobados)                │
└────────────────┬────────────────────────────┘
                 │
         ┌───────▼─────────┐
         │ develop (Staging)│ ← Base para feature branches
         └───┬──────────┬──┘
             │          │
      ┌──────▼─┐  ┌─────▼──────┐
      │ feature/│  │ hotfix/    │
      │ (nuevo) │  │ (urgente)  │
      └────────┘  └────────────┘
```

### Ramas Principales

#### 1. **`main`** — Producción
- **Propósito**: Código estable y listo para producción
- **Quién puede escribir**: Solo después de revisión y aprobación
- **Tags**: Cada release tiene un tag (ej: `v1.0.0`)
- **Protección**: Branch protected (requiere PRs y aprobaciones)

```bash
# Solo lectura para la mayoría
git checkout main
git pull
```

#### 2. **`develop`** — Integración
- **Propósito**: Rama de desarrollo donde se integran features
- **Quién puede escribir**: Desarrolladores después de PR aprobada
- **Base**: Punto de partida para todas las feature branches
- **Protección**: Requiere PR review antes de merge

```bash
# Crear feature desde develop
git checkout develop
git pull
git checkout -b feature/nueva-funcionalidad
```

#### 3. **`feature/*`** — Nuevas Funcionalidades
- **Propósito**: Desarrollar una nueva feature específica
- **Nombrado**: `feature/{descripcion-corta}` (ej: `feature/autenticacion-jugador`)
- **Origen**: Branch desde `develop`
- **Destino**: Merge a `develop` después de PR aprobada
- **Duración**: Temporal — se elimina después de merge

```bash
# Crear feature branch
git checkout develop
git pull
git checkout -b feature/nueva-funcionalidad

# Trabajar y hacer commits...
git push origin feature/nueva-funcionalidad

# Crear PR en GitHub para review
```

#### 4. **`hotfix/*`** — Correcciones Urgentes (Bugs en Producción)
- **Propósito**: Corregir bugs críticos en producción
- **Nombrado**: `hotfix/{descripcion-bug}` (ej: `hotfix/error-calculo-puntuacion`)
- **Origen**: Branch desde `main`
- **Destino**: Merge a `main` Y a `develop` después de PR aprobada
- **Etiqueta**: Se crea tag de version patch (ej: `v1.0.1`)

```bash
# Corregir bug urgente en producción
git checkout main
git pull
git checkout -b hotfix/error-critico

# Arreglar el bug...
git push origin hotfix/error-critico

# Crear PR, hacer merge, crear tag
git tag v1.0.1
git push origin v1.0.1
```

#### 5. **`release/*`** — Preparación de Release (Opcional)
- **Propósito**: Preparar una nueva versión (ver.bump, changelog, etc.)
- **Nombrado**: `release/{version}` (ej: `release/1.1.0`)
- **Origen**: Branch desde `develop`
- **Destino**: Merge a `main` (con tag) y `develop`

---

## Convenciones de Commits

### Formato Convencional (Conventional Commits)

Cada commit debe tener este formato:

```
<tipo>(<scope>): <descripcion>

<cuerpo>

<pie de página>
```

### Tipos de Commits

| Tipo | Descripción | Ejemplo |
|------|-------------|---------|
| `feat` | Nueva funcionalidad | `feat(auth): agregar login de jugador` |
| `fix` | Corrección de bug | `fix(calc): corregir error en puntuación` |
| `docs` | Cambios en documentación | `docs: actualizar README` |
| `style` | Cambios de formato (sin logica) | `style: formatear código con black` |
| `refactor` | Refactorización de código | `refactor(motor): simplificar lógica` |
| `perf` | Mejoras de performance | `perf(ui): optimizar render de interfaz` |
| `test` | Agregar o actualizar tests | `test: agregar tests para MotorJuego` |
| `chore` | Cambios de build, deps, etc. | `chore: actualizar dependencias` |
| `ci` | Cambios en CI/CD | `ci: agregar workflow de tests` |

### Scope (Opcional)

Especifica **qué parte del código** afecta el commit:

```
feat(motor-juego): agregar validación de movimientos
      ^^^^^^^^^^^
      scope = qué módulo afecta
```

**Scopes comunes en este proyecto**:
- `motor-juego` — MotorJuego
- `jugador` — Jugador, JugadorIA, etc.
- `ui` — InterfazUsuario
- `controlador` — ControladorJuego
- `enums` — Enumeraciones
- `tests` — Tests
- `docs` — Documentación
- `config` — Configuración

### Descripción (Requerida)

- **Imperativo**: "agregar", no "agregado" o "agrega"
- **NO capitalizada**: "agregar", no "Agregar"
- **Concisa**: < 50 caracteres
- **Específica**: "corregir error en cálculo" no "arreglado"

**❌ MAL**:
```
git commit -m "cambios en el código"
git commit -m "Arreglé el bug"
git commit -m "updated stuff"
```

**✅ BIEN**:
```
git commit -m "fix(motor-juego): corregir error de puntuación cuando hay empate"
git commit -m "feat(ui): agregar opción para cambiar dificultad"
git commit -m "docs: actualizar guía de instalación"
```

### Cuerpo del Commit (Opcional pero Recomendado)

Proporciona contexto adicional:

```
feat(motor-juego): agregar nueva estrategia de IA

La estrategia Minimax ahora evalúa 3 movimientos adelante
en lugar de solo 1, mejorando significativamente la dificultad.

Cambios clave:
- Implementar algoritmo Minimax
- Agregar cache de evaluaciones
- Optimizar búsqueda con poda alpha-beta

Relacionado con: #42
```

### Pie de Página (Opcional)

Referencia a issues o breaking changes:

```
feat: agregar autenticación de 2FA

BREAKING CHANGE: La API de login ha cambiado de parámetros
Antes: POST /login {usuario, contraseña}
Ahora: POST /login {email, contraseña}

Cierra #123
Relacionado #456
```

### Ejemplos Reales

```
✅ feat(controlador): orquestar nueva ronda con reinicio de movimientos
✅ fix(ui): corregir entrada vacía no validada
✅ refactor(motor): extractrar lógica de ganador a clase Resultado
✅ docs(readme): agregar instrucciones de instalación
✅ test: agregar 15 casos de prueba para MotorJuego
✅ chore: actualizar pytest a v7.2
```

---

## Gestión de Ramas

### Creación de Ramas

```bash
# Crear nueva feature desde develop
git checkout develop
git pull origin develop
git checkout -b feature/nueva-funcionalidad

# O en una línea (Git 2.23+)
git switch -c feature/nueva-funcionalidad
```

### Nombramiento de Ramas

```bash
# ✅ Bueno
feature/autenticacion-jugador
feature/sistema-puntuacion
hotfix/error-calculo
release/1.1.0

# ❌ Malo
feature/Nueva funcionalidad         # Espacios
newfeature                          # Sin prefijo
feature_autenticacion_jugador       # Guion bajo (usar guion)
FEATURE/UPPERCASE                  # Uppercase
feature/hacer-todo                  # Muy vago
```

### Actualizar Rama Local con cambios remotos

```bash
# Traer cambios de develop
git fetch origin develop
git merge origin/develop

# O en una línea (más seguro)
git pull origin develop
```

### Eliminar Ramas

```bash
# Eliminar rama local
git branch -d feature/terminada          # Si está mergeada
git branch -D feature/terminada          # Forzar eliminación

# Eliminar rama remota
git push origin --delete feature/terminada
```

### Ver Ramas Locales y Remotas

```bash
# Listar ramas locales
git branch

# Listar ramas remotas
git branch -r

# Listar ambas
git branch -a

# Listar ramas con último commit
git branch -vv
```

---

## Resolución de Conflictos

### ¿Qué es un Conflicto?

Un conflicto ocurre cuando:
- Dos ramas modifican el MISMO archivo en el MISMO lugar
- Git no puede determinar automáticamente qué versión usar

### Ejemplo de Conflicto

**Rama A** (develop):
```python
def determinar_ganador(mov1, mov2):
    if mov1 == mov2:
        return "Empate"  # ← Modificación A
    ...
```

**Rama B** (feature/cambio):
```python
def determinar_ganador(mov1, mov2):
    if mov1 == mov2:
        return "Draw"  # ← Modificación B
    ...
```

**Git marca conflicto**:
```python
def determinar_ganador(mov1, mov2):
    if mov1 == mov2:
<<<<<<< HEAD (develop)
        return "Empate"
=======
        return "Draw"
>>>>>>> feature/cambio
    ...
```

### Resolver Conflictos (Paso a paso)

#### 1. Identificar conflictos
```bash
git status
# Verás: both modified: src/motor_juego.py
```

#### 2. Abrir archivo conflictivo

El archivo mostrará secciones marca así:
```
<<<<<<< HEAD
... código de la rama actual ...
=======
... código de la rama que estoy mergeando ...
>>>>>>> nombre-rama
```

#### 3. Elegir qué versión mantener

**Opción A**: Mantener versión actual
```python
# Eliminar marcas, mantener código de HEAD
def determinar_ganador(mov1, mov2):
    if mov1 == mov2:
        return "Empate"
    ...
```

**Opción B**: Mantener versión nueva
```python
# Eliminar marcas, mantener código de feature
def determinar_ganador(mov1, mov2):
    if mov1 == mov2:
        return "Draw"
    ...
```

**Opción C**: Combinar ambas (resolver manualmente)
```python
# Mantener lo mejor de ambas
def determinar_ganador(mov1, mov2):
    # Usar traducción consistente
    resultado = "Empate" if mov1 == mov2 else calcular_ganador(mov1, mov2)
    return resultado
```

#### 4. Marcar conflicto como resuelto
```bash
git add src/motor_juego.py
```

#### 5. Completar el merge
```bash
git commit -m "merge: resolver conflictos en motor_juego.py"
```

### Herramientas Visuales

Para conflictos complejos, usa editor visual:

```bash
# Usar VSCode como herramienta de merge
git config merge.tool vscode
git mergetool

# O directamente en el IDE
# VSCode resalta conflictos y ofrece botones: Accept Current | Accept Incoming | Combine
```

---

## Versionado Semántico

### Concepto

El versionado semántico es: **`MAJOR.MINOR.PATCH`**

```
v1.2.3
 │ │ └─ PATCH (arreglos, fixes)
 │ └──── MINOR (nuevas features, compatible hacia atrás)
 └────── MAJOR (cambios incompatibles)
```

### Reglas

| Cambio | Versión | Ejemplo |
|--------|---------|---------|
| Fix o mejora pequeña | `+0.0.1` | `1.0.0` → `1.0.1` |
| Nueva feature compatible | `+0.1.0` | `1.0.1` → `1.1.0` |
| Breaking change | `+1.0.0` | `1.1.1` → `2.0.0` |

### Ejemplos Reales

```
v0.1.0   → Primera versión beta
v0.2.0   → Nueva feature de IA
v0.2.1   → Bug fix en puntuación
v1.0.0   → Versión estable (release 1)
v1.1.0   → Nueva feature: multijugador
v1.1.1   → Hotfix: error de conexión
v2.0.0   → Rediseño completo (breaking)
```

### Cuando hacer release

```
Acumular features → MINOR release (0.1.0, 0.2.0)
Acumular bugs fixes → PATCH release (0.1.1, 0.1.2)
Cambio incompatible → MAJOR release (1.0.0, 2.0.0)
```

---

## Releases y Tags

### Crear un Tag (Etiqueta de Release)

Un tag marca un punto específico en el historial del proyecto.

#### Tag Anotado (Recomendado)

```bash
# Crear tag con descripción
git tag -a v1.0.0 -m "Release 1.0.0: versión estable inicial"

# Empujar tag al repositorio remoto
git push origin v1.0.0

# O empujar todos los tags
git push origin --tags
```

#### Tag Simple

```bash
# Sin descripción (menos recomendado)
git tag v1.0.0
```

### Ver Tags

```bash
# Listar todos los tags
git tag

# Listar tags con descripción
git tag -l -n10

# Ver información de un tag específico
git show v1.0.0

# Ver tags que contienen un commit
git tag --contains <commit-hash>
```

### Creación de Release en GitHub

**Opción 1: Desde línea de comandos**

```bash
# Crear tag localmente
git tag -a v1.0.0 -m "Release 1.0.0"

# Empujar a GitHub
git push origin v1.0.0

# GitHub automáticamente crea "Release" en la pestaña Releases
```

**Opción 2: Desde GitHub UI**

1. Ir a la pestaña "Releases"
2. Click en "Create a new release"
3. Seleccionar tag (o crear nuevo)
4. Agregar título y descripción
5. Publicar release

### Changelog Automático

**Archivo: `.github/CHANGELOG.md`**

```markdown
# Historial de Cambios

## [1.1.0] - 2024-03-20

### Agregado
- Nueva estrategia de IA con algoritmo Minimax
- Soporte para multijugador en red
- Sistema de rankings global

### Arreglado
- Error en cálculo de puntuación con empates
- Interfaz se congelaba en ciertas entradas

### Cambios
- Refactorización de MotorJuego para mejor performance

## [1.0.0] - 2024-02-15

### Agregado
- Versión inicial del juego
- Modos: Humano vs IA, Humano vs Humano
- Sistema de puntuación por ronda
```

---

## Mejores Prácticas

### 1. Commits Frecuentes y Pequeños

```bash
# ✅ BIEN: Commits pequeños y enfocados
git commit -m "feat: agregar validación de entrada"
git commit -m "test: agregarTests para validación"
git commit -m "docs: documentar nuevo módulo de validación"

# ❌ MAL: Commits gigantes con todo mezclado
git commit -m "cambios varios: agregué validación, tests, docs, refactor"
```

**Beneficio**: Fácil revertir solo lo que causó problema.

### 2. Push Frecuentemente

```bash
# Enviar cambios al repositorio remoto durante el día
# Evita perder trabajo si la computadora falla
git push origin feature/tu-feature

# Al menos al final del día
```

### 3. Revisar Cambios Antes de Commit

```bash
# Ver qué cambió antes de commitear
git diff                          # Cambios no staged
git diff --staged                 # Cambios staged

# Stage archivos específicos (no todo)
git add src/motor_juego.py        # Un archivo
git add src/                      # Directorio
git add .                         # Todo (cuidado)
```

### 4. Usar `.gitignore` Correctamente

**`.gitignore` en raíz**:
```
__pycache__/
*.pyc
.pytest_cache/
.venv/
output/
*.log
.idea/
.DS_Store
```

### 5. No Commitear Secretos

```bash
# ❌ NUNCA commitar
API_KEY=sk-1234567890
DATABASE_PASSWORD=secreto123
.env (archivo con credenciales)

# ✅ CORRECTO
.env.example (sin valores reales)
API_KEY=${API_KEY}
DATABASE_PASSWORD=${DATABASE_PASSWORD}
```

### 6. Rebase vs Merge

**Merge** (recomendado para colaboración):
```bash
git checkout develop
git merge feature/nueva-funcion
# Crea commit de merge explícito
```

**Rebase** (limpia historial, pero peligroso colaborativo):
```bash
git checkout feature/nueva-funcion
git rebase develop
# Reescribe historial — ¡NO en ramas compartidas!
```

### 7. Pull Requests (PRs) en GitHub

Siempre hacer PR para code review:

```bash
# Crear feature branch
git checkout -b feature/nueva-funcion
git push origin feature/nueva-funcion

# En GitHub:
# 1. Click "Compare & pull request"
# 2. Agregar descripción detallada
# 3. Pedir review de colegas
# 4. Hacer cambios según feedback
# 5. Merge después de aprobación
```

---

## Comandos Esenciales

### Configuración Inicial

```bash
# Configurar usuario (hacer una sola vez por computadora)
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"

# Ver configuración
git config --list
```

### Clonar y Sincronizar

```bash
# Clonar repositorio
git clone https://github.com/usuario/HolaMundo.git

# Traer cambios del remoto
git fetch origin

# Traer cambios Y mergear
git pull origin develop
```

### Crear y Cambiar Ramas

```bash
# Ver rama actual
git branch

# Crear nueva rama
git branch feature/nueva-funcion
git checkout feature/nueva-funcion

# O en una línea (Git 2.23+)
git switch -c feature/nueva-funcion

# Cambiar a rama existente
git checkout develop
git switch develop
```

### Trabajar con Cambios

```bash
# Ver estado
git status

# Ver diferencias
git diff                    # No staged
git diff --staged           # Staged
git diff HEAD~1             # Comparar con commit anterior

# Stage cambios
git add archivo.py          # Un archivo
git add .                   # Todo

# Unstage cambios
git restore --staged archivo.py

# Descartar cambios locales (⚠️ CUIDADO)
git restore archivo.py

# Commit
git commit -m "feat: descripción concisa"
git commit --amend          # Modificar último commit
```

### Historial

```bash
# Ver commits
git log                     # Historial completo
git log --oneline           # Una línea por commit
git log -n 5                # Últimos 5 commits
git log --graph --all       # Gráfico visual
git log --author="Tu Nombre"
git log -p                  # Con cambios detallados

# Ver un commit específico
git show <commit-hash>
```

### Enviar Cambios

```bash
# Push a rama remota
git push origin feature/nueva-funcion

# Push a develop
git push origin develop

# Push de tags
git push origin v1.0.0
git push origin --tags

# Eliminar rama remota
git push origin --delete feature/terminada
```

### Revertir Cambios

```bash
# Deshacer último commit (mantener cambios)
git reset --soft HEAD~1

# Deshacer último commit (descartar cambios)
git reset --hard HEAD~1

# Crear commit que revierte un cambio anterior
git revert <commit-hash>

# Recuperar rama eliminada
git reflog                  # Ver historial completo
git checkout -b feature/recuperada <hash>
```

### Merge y Rebase

```bash
# Mergear rama
git checkout develop
git merge feature/nueva-funcion

# Rebase (limpiar historial)
git checkout feature/nueva-funcion
git rebase develop

# Resolver conflictos
git status                  # Ver qué tiene conflicto
# Editar archivos, resolver conflictos
git add archivo-resuelto.py
git commit -m "merge: resolver conflictos"
```

### Stash (Guardar Cambios Temporalmente)

```bash
# Guardar cambios sin commitear
git stash

# Ver stash guardados
git stash list

# Recuperar cambios guardados
git stash pop               # Último stash
git stash apply stash@{0}   # Específico

# Descartar stash
git stash drop stash@{0}
```

### Tags

```bash
# Crear tag
git tag -a v1.0.0 -m "Release 1.0.0"

# Listar tags
git tag -l

# Ver información de tag
git show v1.0.0

# Eliminar tag local
git tag -d v1.0.0

# Eliminar tag remoto
git push origin --delete v1.0.0
```

---

## Flujo Completo: Ejemplo Práctico

### Escenario: Implementar Nueva Feature

```bash
# 1. Actualizar develop con cambios remotos
git checkout develop
git pull origin develop

# 2. Crear feature branch
git checkout -b feature/nuevo-juego-modo

# 3. Hacer cambios, hacer commits pequeños
echo 'código nuevo' > src/modo_juego.py
git add src/modo_juego.py
git commit -m "feat(juego): agregar nueva modalidad de juego"

echo 'test' > tests/test_modo_juego.py
git add tests/test_modo_juego.py
git commit -m "test: agregar pruebas para nueva modalidad"

# 4. Empujar a remoto
git push origin feature/nuevo-juego-modo

# 5. En GitHub: Crear Pull Request, pedir review

# 6. Si hay cambios solicitados, hacer commits adicionales
# (Van automáticamente a la PR)

# 7. Una vez aprobada, mergear en GitHub (o línea de comandos)
git checkout develop
git pull origin develop
git merge feature/nuevo-juego-modo
git push origin develop

# 8. Eliminar rama (en GitHub o local)
git branch -d feature/nuevo-juego-modo
git push origin --delete feature/nuevo-juego-modo
```

### Flujo de Hotfix (Bug Urgente)

```bash
# 1. Crear hotfix desde main (producción)
git checkout main
git pull origin main
git checkout -b hotfix/error-critico

# 2. Arreglar el bug
git add src/motor_juego.py
git commit -m "fix(motor): corregir error crítico en cálculo"

# 3. Mergear a main
git checkout main
git merge hotfix/error-critico
git push origin main

# 4. Crear tag de version (patch bump)
git tag -a v1.0.1 -m "Hotfix: error crítico"
git push origin v1.0.1

# 5. IMPORTANTE: También mergear a develop
git checkout develop
git merge hotfix/error-critico
git push origin develop

# 6. Eliminar rama hotfix
git branch -d hotfix/error-critico
git push origin --delete hotfix/error-critico
```

---

## Checklist de Versionado

Antes de hacer push o PR, verifica:

- [ ] ¿He hecho commits frecuentes y pequeños?
- [ ] ¿Cada commit tiene título descriptivo (feat, fix, etc.)?
- [ ] ¿No he cometido archivos sensibles (.env, contraseñas)?
- [ ] ¿He actualizado con `git pull` antes de push?
- [ ] ¿Estoy en la rama correcta?
- [ ] ¿He testado los cambios localmente?
- [ ] ¿Mi PR tiene descripción clara?
- [ ] ¿El historial es limpio (sin "WIP", "fix fix", etc.)?
- [ ] ¿He seguido las convenciones de nombres de ramas?
- [ ] ¿He etiquetado correctamente con tags/releases?

---

## Recursos

- [Git Official Documentation](https://git-scm.com/doc)
- [GitHub Flow](https://guides.github.com/introduction/flow/)
- [Semantic Versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Oh Shit, Git!?](https://ohshitgit.com/) — Soluciones para errores comunes
- `test: agregar pruebas unitarias para módulo de usuarios`
- `chore: actualizar dependencias del proyecto`

## **Control de cambios:**

### Buenas prácticas:
- Un commit por tarea completada
- Incluir archivos relacionados en el mismo commit
- Evitar commits con cambios no relacionados
- **SIEMPRE** crear nueva rama antes de implementar funcionalidades

### Revisión antes del commit:
- Verificar que no hay archivos temporales incluidos
- Revisar que los cambios sean coherentes
- Asegurar que el mensaje describe claramente lo realizado
- Comprobar que la funcionalidad esté completamente implementada

## **Gestión de releases:**

### Flujo de release:
```bash
# Crear rama de release desde develop
git checkout develop
git checkout -b release/v1.0.0

# Hacer ajustes finales y testing
# ...

# Merge a main para release
git checkout main
git merge release/v1.0.0
git tag v1.0.0

# Merge de vuelta a develop
git checkout develop
git merge release/v1.0.0

# Limpiar rama de release
git branch -d release/v1.0.0
```

### Versionado semántico:
- **MAJOR** (X.0.0): Cambios incompatibles en la API
- **MINOR** (0.X.0): Funcionalidades nuevas compatibles
- **PATCH** (0.0.X): Correcciones de errores compatibles