# 📝 Estilo de Commit para GitHub Copilot

Instrucciones para que GitHub Copilot genere commits profesionales y coherentes.

## Formato General

Cada commit debe seguir este formato **STRICT**:

```
<tipo>(<scope>): <descripción-corta>

<descripción-detallada>

<pie-de-página>
```

## Reglas en Español

### 1. **Tipo de Commit** (Requerido)

| Tipo | Uso | Ejemplo |
|------|-----|---------|
| `feat` | Nueva funcionalidad | `feat(motor): agregar validación de movimientos` |
| `fix` | Corrección de bug | `fix(jugador): corregir entrada inválida` |
| `refactor` | Reorganización sin cambiar funcionalidad | `refactor(jugador): extraer lógica de validación` |
| `test` | Agregar o mejorar tests | `test: agregar 15 casos para MotorJuego` |
| `docs` | Cambios de documentación | `docs: actualizar README con ejemplos` |
| `style` | Formato (black, lint) | `style: aplicar formato con black` |
| `chore` | Dependencias, build, configuración | `chore: actualizar pytest a v7.4` |
| `ci` | GitHub Actions, workflows | `ci: agregar workflow de tests` |
| `perf` | Mejoras de performance | `perf(motor): optimizar búsqueda de ganador` |

### 2. **Scope** (Opcional pero Recomendado)

Especifica **qué módulo/clase** afecta:

```
feat(motor): ...         # Archivo: src/motor_juego.py
feat(jugador): ...       # Archivo: src/jugador.py
feat(ui): ...            # Archivo: src/interfaz_usuario.py
feat(controlador): ...   # Archivo: src/controlador_juego.py
feat(enums): ...         # Archivo: src/enums.py
feat(tests): ...         # Archivos en tests/
feat(docs): ...          # Archivos en .github/docs/
feat(config): ...        # Configuración (pyproject.toml, etc)
```

### 3. **Descripción Corta** (Requerida)

- **Imperativo**: "agregar", NO "agregado" o "agregué"
- **Minúscula**: empezar con minúscula
- **Concisa**: < 50 caracteres
- **Específica**: no use "cambios varios", "arreglos", etc.

**❌ Evitar**:
```
bad: cambios en el código
bad: Arreglé el bug
bad: updated stuff
bad: fix fix fix
```

**✅ Correcto**:
```
good: agregar validación de entrada en jugador
good: corregir cálculo de puntuación con empate
good: refactorizar lógica de determinar_ganador
```

### 4. **Cuerpo del Commit** (Opcional)

Proporciona contexto adicional cuando es necesario:

```
feat(motor): agregar estrategia Minimax para IA

Implementar algoritmo Minimax que evalúa 3 movimientos
adelante en lugar de solo 1. Esto mejora significativamente
la dificultad del modo IA.

Cambios clave:
- Implementar clase EstrategiaMinimáx
- Agregar caché de evaluaciones
- Optimizar con poda alpha-beta

Rendimiento: -30% tiempo búsqueda
Pruebas: 12/12 pasando
```

### 5. **Pie de Página** (Opcional)

Referencia a issues:

```
feat: agregar autenticación 2FA

...cuerpo...

Cierra #123
Relacionado #456
BREAKING CHANGE: API login cambia parámetros
```

---

## Casos por Tipo de Commit

### `feat` — Nueva Funcionalidad
```
feat(motor): agregar validación de movimientos
feat(jugador): permitir seleccionar dificultad
feat(ui): mostrar historial de rondas
```

### `fix` — Corrección de Bug
```
fix(jugador): corregir entrada vacía no validada
fix(motor): error al calcular ganador con empate
fix(ui): interfaz congelada con input de 100+ caracteres
```

### `refactor` — Reorganización
```
refactor(motor): extraer lógica de ganador a clase Resultado
refactor(jugador): simplificar constructor
refactor(controlador): separar lógica de orquestación
```

### `test` — Tests
```
test: agregar 15 casos para MotorJuego.determinar_ganador
test(jugador): verificar herencia de JugadorHumano
test(integration): flujo completo de 1 ronda
```

### `docs` — Documentación
```
docs: actualizar README con instrucciones
docs(structure): documentar organización de carpetas
docs(api): agregar docstrings a todas las clases
```

### `style` — Formato/Lint
```
style: aplicar formato con black en src/
style: resolver warnings de pylint
```

### `chore` — Mantenimiento
```
chore: actualizar pytest de 7.2 a 7.4
chore: agregar .gitignore para __pycache__
chore: bump version a 0.2.0
```

### `ci` — CI/CD
```
ci: agregar GitHub Actions workflow para tests
ci: configurar linter automático en PRs
```

### `perf` — Performance
```
perf(motor): optimizar búsqueda de ganador -40%
perf(ui): caché de opciones para input rápido
```

---

## Checklist Antes de Commitear

- [ ] ¿El tipo es válido? (feat, fix, refactor, etc.)
- [ ] ¿El scope es correcto? (motor, jugador, ui, etc.)
- [ ] ¿La descripción está en imperativo?
- [ ] ¿Es específico? (no "cambios varios")
- [ ] ¿< 50 caracteres de título?
- [ ] ¿Incluyo cuerpo si es cambio complejo?
- [ ] ¿He probado el código localmente?
- [ ] ¿No hay código comentado o debugger?
- [ ] ¿El historial es limpio?

---

## Ejemplos Completos (Reales)

```
✅ feat(motor): agregar estrategia de IA Minimax

Implementar algoritmo Minimax que evalúa 3 movimientos
adelante. Mejora significativamente la dificultad.

- Clase EstrategiaMinimáx con poda alpha-beta
- Caché de evaluaciones para performance
- Tests: 12/12 pasando

Performance: -30% tiempo búsqueda


✅ fix(ui): corregir validación de entrada vacía

El usuario podía ingresar espacios en blanco y se
aceptaba como entrada válida.

Ahora:
- strip() antes de validar
- Rechaza entradas vacías/solo espacios
- Muestra mensaje de error más claro

Cierra #42


✅ refactor(jugador): extraer lógica de validación

Mover validación de entrada a método privado
_validar_opcion() para mejor testabilidad.

Cambios:
- JugadorHumano.obtener_eleccion() más limpio
- Método _validar_opcion() testeable
- 100% cobertura de tests

Ningún cambio de comportamiento.
```

---

## Recursos

- [Conventional Commits](https://www.conventionalcommits.org/)
- [Git commit best practices](https://cbea.ms/git-commit/)
