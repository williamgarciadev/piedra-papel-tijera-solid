# Juego de Piedra, Papel o Tijera - Refactorizado

## 🎯 Descripción
Implementación del clásico juego de Piedra, Papel o Tijera aplicando principios SOLID, código limpio y arquitectura mantenible.

## 🏗️ Arquitectura

### Principios SOLID Aplicados:
- **S - Responsabilidad Única**: Cada clase tiene una función específica
- **O - Abierto/Cerrado**: Fácil extensión con nuevos tipos de jugadores
- **L - Sustitución de Liskov**: Las subclases mantienen el comportamiento esperado  
- **I - Segregación de Interfaces**: Interfaces específicas y pequeñas
- **D - Inversión de Dependencias**: Dependencia de abstracciones

### Estructura del Código:
```
src/
├── enums.py              # Constantes y enumeraciones
├── jugador.py            # Clases de jugadores (humano/computadora)  
├── motor_juego.py        # Lógica de reglas del juego
├── interfaz_usuario.py   # Presentación y UX
├── controlador_juego.py  # Orquestación del flujo
└── __init__.py          # Configuración del paquete
```

## 🚀 Ejecución
```bash
python main.py
```

## ✨ Características
- **Extensible**: Fácil agregar nuevos modos de juego
- **Mantenible**: Código organizado por responsabilidades
- **Testeable**: Cada módulo puede probarse independientemente
- **Legible**: Comentarios en español y nombres descriptivos

## 🔄 Comparación con la versión original
- **Antes**: Un archivo monolítico de 78 líneas
- **Después**: 6 módulos especializados con responsabilidades claras
- **Beneficios**: Mayor mantenibilidad, extensibilidad y testabilidad