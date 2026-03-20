# 🏗️ Principios SOLID y Código Limpio

Una guía práctica para escribir código mantenible, extensible y resiliente en este proyecto.

## 📋 Tabla de Contenidos

1. [Principios SOLID](#principios-solid)
2. [Código Limpio](#código-limpio)
3. [Ejemplos Prácticos](#ejemplos-prácticos)
4. [Anti-patrones Comunes](#anti-patrones-comunes)

---

## Principios SOLID

Los 5 principios SOLID garantizan que el código sea fácil de entender, modificar y extender.

### S — Single Responsibility Principle (SRP)

**Definición**: Una clase debe tener UNA sola razón para cambiar. Cada clase debe ser responsable de una única cosa.

**Aplicación en el proyecto**:
- `Jugador` → Gestiona los datos del jugador (nombre, puntuación, historial)
- `MotorJuego` → Gestiona la lógica del juego (quién gana, turnos, rondas)
- `InterfazUsuario` → Gestiona SOLO la presentación (entrada, salida, pantalla)
- `ControladorJuego` → Orquesta las interacciones entre las clases

**❌ MAL** (violaría SRP):
```python
class Juego:
    def obtener_entrada_usuario(self):        # Responsabilidad 1: UI
        ...
    
    def determinar_ganador(self):             # Responsabilidad 2: Lógica
        ...
    
    def guardar_en_base_datos(self):          # Responsabilidad 3: Persistencia
        ...
    
    def enviar_email_resultado(self):         # Responsabilidad 4: Comunicación
        ...
```

**✅ BIEN** (cada clase una responsabilidad):
```python
class Jugador:
    """Responsabilidad: Gestionar datos del jugador"""
    def __init__(self, nombre):
        self.nombre = nombre
        self.puntuacion = 0

class MotorJuego:
    """Responsabilidad: Lógica del juego"""
    def determinar_ganador(self, movimiento1, movimiento2):
        ...

class InterfazUsuario:
    """Responsabilidad: Interacción con el usuario"""
    def obtener_entrada(self):
        ...
```

---

### O — Open/Closed Principle (OCP)

**Definición**: Las clases deben estar **ABIERTAS para extensión pero CERRADAS para modificación**. 

Significa: puedes AÑADIR nuevas funcionalidades sin tocar el código existente.

**Aplicación en el proyecto**:
- Si necesitas agregar un nuevo tipo de movimiento (fuego, agua, etc.), extensas `Movimiento` sin modificar la clase base
- Si necesitas nuevas estrategias de IA, agregas nuevas clases que implementen la interfaz sin tocar `MotorJuego`

**❌ MAL** (violaría OCP — hay que modificar código existente):
```python
class MotorJuego:
    def determinar_ganador(self, mov1, mov2):
        if mov1 == "piedra" and mov2 == "tijera":
            return "Ganador: Jugador 1"
        elif mov1 == "papel" and mov2 == "piedra":
            return "Ganador: Jugador 1"
        # CADA VEZ QUE AÑADES UN MOVIMIENTO, MODIFICAS ESTA FUNCIÓN
        elif mov1 == "fuego" and mov2 == "papel":  # Nueva línea — mala idea
            return "Ganador: Jugador 1"
```

**✅ BIEN** (extensible sin modificar):
```python
class Movimiento:
    """Clase base — cerrada para modificación"""
    def vence_a(self, otro):
        raise NotImplementedError

class Piedra(Movimiento):
    def vence_a(self, otro):
        return isinstance(otro, Tijera)

class Fuego(Movimiento):  # Nuevo movimiento — extiende sin tocar código antiguo
    def vence_a(self, otro):
        return isinstance(otro, Papel)

class MotorJuego:
    """Abierto para extensión — no cambia although haya nuevos movimientos"""
    def determinar_ganador(self, mov1, mov2):
        if mov1.vence_a(mov2):
            return "Ganador: Jugador 1"
        elif mov2.vence_a(mov1):
            return "Ganador: Jugador 2"
        else:
            return "Empate"
```

---

### L — Liskov Substitution Principle (LSP)

**Definición**: Los objetos derivados DEBEN poder USARSE en lugar de los objetos base sin romper el programa.

Si heredas de una clase, el comportamiento debe ser consistente.

**Aplicación en el proyecto**:
- Si `Jugador` es la clase base, `JugadorHumano` y `JugadorIA` deben funcionar exactamente igual donde se use `Jugador`

**❌ MAL** (violaría LSP):
```python
class Jugador:
    def hacer_movimiento(self):
        """Retorna un movimiento"""
        pass

class JugadorHumano(Jugador):
    def hacer_movimiento(self):
        return self.obtener_input_usuario()  # Retorna str

class JugadorIA(Jugador):
    def hacer_movimiento(self):
        return random.choice([Piedra(), Papel(), Tijera()])  # Retorna Objeto
        # ❌ DIFERENTE TIPO — no es substitible
```

**✅ BIEN** (substitible):
```python
class Jugador(ABC):
    @abstractmethod
    def hacer_movimiento(self) -> Movimiento:
        pass

class JugadorHumano(Jugador):
    def hacer_movimiento(self) -> Movimiento:
        entrada = self.obtener_input_usuario()
        return self.convertir_a_movimiento(entrada)  # Retorna Movimiento

class JugadorIA(Jugador):
    def hacer_movimiento(self) -> Movimiento:
        return random.choice([Piedra(), Papel(), Tijera()])  # También Movimiento
        # ✅ MISMO TIPO — substitible

# Ahora ambas funcionan igual:
def jugar_ronda(jugador1: Jugador, jugador2: Jugador):
    mov1 = jugador1.hacer_movimiento()  # Funciona con Humano o IA
    mov2 = jugador2.hacer_movimiento()  # Funciona con Humano o IA
```

---

### I — Interface Segregation Principle (ISP)

**Definición**: Los clientes NO deben depender de interfaces que no usan. Mejor muchas interfaces pequeñas que una interfaz gigante.

**Aplicación en el proyecto**:
- `Jugador` no debe tener métodos para cosas que solo necesita `ControladorJuego`
- Si una clase solo observa el juego, no está forzada a implementar métodos de "jugar"

**❌ MAL** (interfaz monolítica):
```python
class JugadorInterface:
    def hacer_movimiento(self):           # Para: Jugador
        pass
    
    def actualizar_puntuacion(self):      # Para: MotorJuego
        pass
    
    def obtener_estadisticas_json(self):  # Para: API
        pass
    
    def enviar_notificacion_push(self):   # Para: Sistema de alertas
        pass
    
    def guardar_en_db(self):              # Para: Persistencia
        pass
    
    # Una clase implementa TODAS aunque solo use 2 métodos

class JugadorHumano(JugadorInterface):
    def hacer_movimiento(self):
        ...
    def actualizar_puntuacion(self):
        ...
    def obtener_estadisticas_json(self):  # NO LO NECESITO
        raise NotImplementedError
    def enviar_notificacion_push(self):   # NO LO NECESITO
        raise NotImplementedError
    def guardar_en_db(self):              # NO LO NECESITO
        raise NotImplementedError
```

**✅ BIEN** (interfaces pequeñas y específicas):
```python
class Jugador(ABC):
    """Interface mínima — solo lo esencial"""
    @abstractmethod
    def hacer_movimiento(self) -> Movimiento:
        pass
    
    @abstractmethod
    def actualizar_puntuacion(self, puntos: int):
        pass

class PersistibleEnDB(ABC):
    """Interfaz separada para persistencia"""
    @abstractmethod
    def guardar(self):
        pass

class Reportable(ABC):
    """Interfaz separada para reportes"""
    @abstractmethod
    def obtener_estadisticas_json(self):
        pass

# Cada clase implementa SOLO lo que necesita:
class JugadorHumano(Jugador, Reportable):
    def hacer_movimiento(self) -> Movimiento:
        ...
    def actualizar_puntuacion(self, puntos: int):
        ...
    def obtener_estadisticas_json(self):
        ...

class JugadorIA(Jugador, PersistibleEnDB):
    def hacer_movimiento(self) -> Movimiento:
        ...
    def actualizar_puntuacion(self, puntos: int):
        ...
    def guardar(self):
        ...
```

---

### D — Dependency Inversion Principle (DIP)

**Definición**: Depende de **abstracciones**, no de implementaciones concretas.

- Las clases de alto nivel NO deben depender de clases de bajo nivel
- Ambas deben depender de abstracciones

**Aplicación en el proyecto**:
- `MotorJuego` no debe depender directamente de `JugadorHumano` o `JugadorIA`
- `MotorJuego` debe depender de la abstracción `Jugador`

**❌ MAL** (depende de implementación concreta):
```python
class MotorJuego:
    def __init__(self):
        self.jugador1 = JugadorHumano()      # Dependencia directa
        self.jugador2 = JugadorIA()          # Dependencia directa
        # Si quiero cambiar a 2 JugadoresIA, tengo que modificar esto

    def jugar_ronda(self):
        mov1 = self.jugador1.hacer_movimiento()
        mov2 = self.jugador2.hacer_movimiento()
```

**✅ BIEN** (inyección de dependencias):
```python
class MotorJuego:
    def __init__(self, jugador1: Jugador, jugador2: Jugador):
        # Las dependencias se INYECTAN — no se crean aquí
        # MotorJuego genera NO SABE quién es quién
        self.jugador1 = jugador1
        self.jugador2 = jugador2

    def jugar_ronda(self):
        mov1 = self.jugador1.hacer_movimiento()
        mov2 = self.jugador2.hacer_movimiento()

# El CONTROLADOR decide qué tipo de jugadores:
def main():
    jugador_humano = JugadorHumano("Carlos")
    jugador_ia = JugadorIA(dificultad="media")
    
    motor = MotorJuego(jugador_humano, jugador_ia)
    motor.jugar_ronda()
    
    # Otro día, cambio a 2 jugadores humanos SIN TOCAR MotorJuego:
    jugador2_humano = JugadorHumano("Ana")
    motor2 = MotorJuego(jugador_humano, jugador2_humano)
```

---

## Código Limpio

Más allá de SOLID, el código limpio exige disciplina en cada línea.

### Nombres Significativos

**❌ MAL**:
```python
def fn(x, y):                    # Nombres de una letra
    if x > 5:                    # ¿Qué es x?
        z = y * 2                # ¿Qué es z?
    return z

m = [1, 2, 3, 4, 5]             # ¿Qué es m?
for i in m:                      # Variables sin contexto
    print(i)
```

**✅ BIEN**:
```python
def calcular_bonificacion(puntuacion_ronda, multiplicador_nivel):
    if puntuacion_ronda > UMBRAL_BONIFICACION:
        bonificacion = puntuacion_ronda * multiplicador_nivel
    return bonificacion

puntuaciones_jugadores = [85, 92, 78, 95]
for puntuacion in puntuaciones_jugadores:
    print(f"Puntuación: {puntuacion}")
```

### Funciones Pequeñas y Enfocadas

**❌ MAL** (God Function — hace todo):
```python
def manejar_turno_del_jugador(jugador, juego, entrada_usuario):
    # Validar entrada
    if not entrada_usuario:
        print("Entrada vacia")
    elif entrada_usuario not in ["piedra", "papel", "tijera"]:
        print("Movimiento invalido")
        return False
    
    # Convertir entrada a movimiento
    if entrada_usuario == "piedra":
        movimiento = Piedra()
    elif entrada_usuario == "papel":
        movimiento = Papel()
    else:
        movimiento = Tijera()
    
    # Actualizar juego
    juego.movimientos_actuales.append(movimiento)
    juego.turno_actual += 1
    
    # Verificar si alguien ganó
    if juego.turno_actual == 2:
        ganador = determinar_ganador(juego)
        juego.ganador = ganador
        juego.estado = "finalizado"
        print(f"¡{ganador} ganó la ronda!")
    
    # Actualizar puntuación
    if juego.ganador == jugador.nombre:
        jugador.puntuacion += 10
    
    return True
```

**✅ BIEN** (funciones pequeñas y específicas):
```python
def obtener_movimiento_validado(entrada_usuario: str) -> Movimiento:
    """Convierte entrada del usuario a objeto Movimiento. Valida primero."""
    if not entrada_usuario or entrada_usuario not in ["piedra", "papel", "tijera"]:
        raise ValueError(f"Movimiento inválido: {entrada_usuario}")
    
    mapa_movimientos = {
        "piedra": Piedra(),
        "papel": Papel(),
        "tijera": Tijera(),
    }
    return mapa_movimientos[entrada_usuario]

def registrar_movimiento_en_ronda(juego: MotorJuego, movimiento: Movimiento):
    """Registra un movimiento en la ronda actual."""
    juego.movimientos_actuales.append(movimiento)
    juego.turno_actual += 1

def finalizar_ronda_si_lista(juego: MotorJuego) -> bool:
    """Si ambos jugadores han jugado, finaliza la ronda. Retorna True si se finalizó."""
    if juego.turno_actual < 2:
        return False
    
    ganador = juego.determinar_ganador()
    juego.ganador = ganador
    juego.estado = "finalizado"
    return True

def manejar_turno_del_jugador(juego: MotorJuego, jugador: Jugador, entrada: str):
    """Orquesta el turno del jugador."""
    try:
        movimiento = obtener_movimiento_validado(entrada)
        registrar_movimiento_en_ronda(juego, movimiento)
        
        if finalizar_ronda_si_lista(juego):
            jugador.actualizar_puntuacion(ganador=juego.ganador)
            print(f"¡Ronda finalizada! Ganador: {juego.ganador}")
    except ValueError as e:
        print(f"Error: {e}")
```

### Variables y Constantes

**❌ MAL**:
```python
MAGIC_NUMBER_7 = 7  # ¿Por qué 7?
x = 100             # Qué cantidad?
```

**✅ BIEN**:
```python
PUNTOS_POR_VICTORIA = 10
INTENTOS_MAXIMOS_ENTRADA_INVALIDA = 3
RONDAS_PARA_GANAR_PARTIDA = 5

puntuacion_jugador_inicial = 0
tiempo_limite_turno_segundos = 30
```

### Manejo de Errores

**❌ MAL** (ignora errores o es vago):
```python
def leer_puntuacion():
    try:
        return int(input("Puntuación: "))
    except:              # ¿Qué error especifico?
        print("Error")
        return 0

def obtener_entrada_usuario():
    entrada = input("Tu movimiento: ")
    return entrada  # Podría ser None o vacío — sin validar
```

**✅ BIEN** (manejo específico y validación):
```python
def leer_puntuacion_valida() -> int:
    """Lee y valida un entero positivo del usuario."""
    while True:
        try:
            entrada = input("Ingresa tu puntuación: ")
            puntuacion = int(entrada)
            if puntuacion < 0:
                print("La puntuación debe ser positiva.")
                continue
            return puntuacion
        except ValueError:
            print("Por favor, ingresa un número entero válido.")

def obtener_entrada_usuario_con_validacion() -> str:
    """Obtiene entrada y valida que no esté vacía."""
    while True:
        entrada = input("Tu movimiento (piedra/papel/tijera): ").lower().strip()
        if entrada:
            return entrada
        else:
            print("La entrada no puede estar vacía.")
```

### Documentación y Comentarios

**❌ MAL** (comentarios obvios o desactualizados):
```python
def sumar(a, b):
    # Suma a y b
    return a + b  # Retorna la suma

# Inicializar contador
contador = 0  # Variable contador
```

**✅ BIEN** (comentarios que EXPLICAN el POR QUÉ):
```python
def calcular_puntuacion_final_con_bonificacion(puntuacion_base: int, nivel_dificultad: int) -> int:
    """
    Calcula la puntuación final aplicando un modificador por nivel de dificultad.
    
    La bonificación es progresiva: mayor dificultad = mayor multiplicador.
    Esto motiva al jugador a aumentar la dificultad.
    
    Args:
        puntuacion_base: Puntuación obtenida en la ronda
        nivel_dificultad: Nivel seleccionado (1 = fácil, 3 = difícil)
    
    Returns:
        Puntuación final aplicada bonificación
    
    Ejemplo:
        >>> calcular_puntuacion_final_con_bonificacion(50, 3)
        150  # 50 * 3
    """
    multiplicador = 1.0 + (nivel_dificultad * 0.5)
    return int(puntuacion_base * multiplicador)
```

---

## Ejemplos Prácticos

### Ejemplo 1: Refactorizar un Controlador

**❌ Antes** (viola SRP y DIP):
```python
class ControladorJuego:
    def __init__(self):
        self.jugador1 = JugadorHumano()
        self.jugador2 = JugadorIA()
        self.rondas = 0
        self.puntos_j1 = 0
        self.puntos_j2 = 0
    
    def jugar(self):
        entrada = input("Piedra (P), Papel (A), Tijera (T): ")
        
        # Validar
        if entrada not in ["P", "A", "T"]:
            print("Entrada inválida")
            return
        
        # Convertir
        if entrada == "P":
            mov = "piedra"
        elif entrada == "A":
            mov = "papel"
        else:
            mov = "tijera"
        
        # Jugar
        mov_ia = random.choice(["piedra", "papel", "tijera"])
        
        # Determinar ganador (lógica incrustada)
        if mov == "piedra" and mov_ia == "tijera":
            self.puntos_j1 += 1
        elif mov == "papel" and mov_ia == "piedra":
            self.puntos_j1 += 1
        elif mov == "tijera" and mov_ia == "papel":
            self.puntos_j1 += 1
        else:
            self.puntos_j2 += 1
        
        # Mostrar resultado
        print(f"Tú: {mov} | IA: {mov_ia} | Puntos: {self.puntos_j1} - {self.puntos_j2}")
```

**✅ Después** (respeta SOLID):
```python
class ControladorJuego:
    """Orquesta el flujo del juego. Inyecta dependencias."""
    
    def __init__(self, jugador1: Jugador, jugador2: Jugador, motor: MotorJuego):
        self.jugador1 = jugador1
        self.jugador2 = jugador2
        self.motor = motor
        self.interfaz = InterfazUsuario()
    
    def ejecutar_ronda(self):
        """Ejecuta una ronda completa."""
        try:
            entrada = self.interfaz.solicitar_movimiento()
            movimiento_j1 = self._obtener_movimiento_validado(entrada)
            movimiento_j2 = self.jugador2.hacer_movimiento()
            
            resultado = self.motor.jugar_ronda(movimiento_j1, movimiento_j2)
            self.interfaz.mostrar_resultado(resultado)
            
        except MovimientoInvalidoError as e:
            self.interfaz.mostrar_error(f"Movimiento inválido: {e}")
    
    def _obtener_movimiento_validado(self, entrada: str) -> Movimiento:
        """Convierte entrada a Movimiento, lanzando excepción si es inválida."""
        try:
            return ParseadorMovimiento.de_entrada(entrada)
        except ValueError:
            raise MovimientoInvalidoError(f"Entrada '{entrada}' no reconocida")
```

---

## Anti-patrones Comunes

### 1. God Object (Objeto Dios)

**❌ MAL**: Una clase que lo hace TODO (SRP violation)
```python
class Juego:
    # ... 50 métodos, 20 atributos
```

**✅ BIEN**: Dividir en responsabilidades
- `Jugador` — datos del jugador
- `MotorJuego` — lógica
- `InterfazUsuario` — UI
- `ControladorJuego` — orquestación

### 2. Tight Coupling (Acoplamiento Fuerte)

**❌ MAL**: Las clases se conocen directamente
```python
class MotorJuego:
    def __init__(self):
        self.jugador_humano = JugadorHumano()  # Dependencia directa
        self.jugador_ia = JugadorIA()          # No puedo cambiar fácilmente
```

**✅ BIEN**: Inyección de dependencias
```python
class MotorJuego:
    def __init__(self, j1: Jugador, j2: Jugador):
        self.jugador1 = j1  # Flexible, desacoplado
        self.jugador2 = j2
```

### 3. Flag Arguments (Argumentos Booleanos)

**❌ MAL**:
```python
def manejar_movimiento(entrada: str, es_ronda_final: bool, debe_guardar: bool):
    # Comportamiento diferente según flags — confuso
    if es_ronda_final:
        ...
    if debe_guardar:
        ...
```

**✅ BIEN**: Métodos específicos
```python
def manejar_movimiento(entrada: str):
    # Una responsabilidad clara

def finalizar_ronda(entrada: str):
    # Método específico para fin de ronda

def guardar_resultado(resultado):
    # Método específico para guardar
```

### 4. Commentar Código Malo (en lugar de mejorarlo)

**❌ MAL**:
```python
# Este código es confuso pero funciona — no tocar
x = (y * 2 + z) / (a - b if a != b else 1)
```

**✅ BIEN**: Refactorizar para claridad
```python
def calcular_promedio_ponderado(valor: int, peso: int, factor_ajuste: int) -> int:
    divisor = factor_ajuste if factor_ajuste != 0 else 1
    return (valor * peso + valor) / divisor
```

---

## Checklist de Implementación

Antes de dar por "completo" un cambio de código, verifica:

- [ ] ¿Cada clase tiene UNA sola responsabilidad? (SRP)
- [ ] ¿Puedo extender sin modificar código existente? (OCP)
- [ ] ¿Los objetos derivados son substitibles? (LSP)
- [ ] ¿Las interfaces son mínimas y específicas? (ISP)
- [ ] ¿Las dependencias se inyectan, no se crean? (DIP)
- [ ] ¿Los nombres son descriptivos y sin ambigüedad? (Clean Code)
- [ ] ¿Las funciones son pequeñas (&lt; 20 líneas)? (Clean Code)
- [ ] ¿Hay manejo explícito de errores? (Clean Code)
- [ ] ¿Los comentarios explican EL POR QUÉ, no el QUÉ? (Clean Code)
- [ ] ¿Evité God Objects y acoplamiento fuerte? (Anti-patrones)

---

## Recursos y Referencias

- **Clean Code** — Robert C. Martin (Uncle Bob)
- **The Pragmatic Programmer** — Hunt & Thomas
- **Refactoring** — Martin Fowler
- **Design Patterns** — Gang of Four (GoF)

