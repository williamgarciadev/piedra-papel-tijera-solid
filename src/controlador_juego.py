"""
Controlador principal del juego - Responsabilidad única: Orquestar el flujo del juego.

El controlador coordina las interacciones entre:
- InterfazUsuario (presentación)
- MotorJuego (lógica)
- Jugador (estado)

Implementa el patrón MVC ligero para separación de responsabilidades.
"""
from .enums import Opcion, ResultadoRonda
from .jugador import JugadorHumano, JugadorComputadora
from .motor_juego import MotorJuego
from .interfaz_usuario import InterfazUsuario
from .dto import RondaInfo


class ControladorJuego:
    """Controla el flujo principal del juego.
    
    Orquesta las interacciones entre las diferentes capas:
    - Obtiene entrada del jugador vía InterfazUsuario
    - Gestiona la lógica del juego vía MotorJuego
    - Mantiene estado de jugadores
    - Coordina rondas completas
    """
    
    def __init__(self):
        """Inicializa el controlador con los jugadores y componentes necesarios."""
        self.jugador_humano = JugadorHumano()
        self.jugador_computadora = JugadorComputadora()
        self.motor = MotorJuego()
        self.interfaz = InterfazUsuario()
    
    def iniciar_juego(self) -> None:
        """Inicia y controla el bucle principal del juego.
        
        Flujo:
        1. Mostrar bienvenida
        2. Loop principal:
           - Mostrar menú
           - Obtener elección jugador
           - Si SALIR: romper
           - Jugar ronda
        3. Mostrar resultado final
        """
        self.interfaz.mostrar_bienvenida()
        
        while True:
            self.interfaz.mostrar_menu()
            eleccion_jugador = self.jugador_humano.obtener_eleccion()
            
            # Si el jugador elige salir, terminar el juego
            if eleccion_jugador == Opcion.SALIR:
                break
            
            # Obtener elección de la computadora y jugar la ronda
            eleccion_computadora = self.jugador_computadora.obtener_eleccion()
            self._jugar_ronda(eleccion_jugador, eleccion_computadora)
        
        # Mostrar resultado final
        self.interfaz.mostrar_resultado_final(self.jugador_humano, self.jugador_computadora)
    
    def _jugar_ronda(self, eleccion_jugador: Opcion, eleccion_computadora: Opcion) -> RondaInfo:
        """Juega una ronda completa.
        
        Flujo desde la perspectiva del controlador:
        1. Determinar ganador usando MotorJuego
        2. Mostrar resultado con InterfazUsuario
        3. Actualizar puntuación
        4. Mostrar puntuación actualizada
        
        Args:
            eleccion_jugador: Opción elegida por el jugador
            eleccion_computadora: Opción elegida por la computadora
            
        Returns:
            RondaInfo: Información encapsulada de la ronda completada
        """
        # 1. DETERMINAR GANADOR (lógica pura)
        resultado = self.motor.determinar_ganador(eleccion_jugador, eleccion_computadora)
        
        # 2. CREAR DTO CON INFORMACIÓN DE LA RONDA
        ganador_nombre = self._obtener_nombre_ganador(resultado)
        ronda_info = RondaInfo(
            eleccion_jugador=eleccion_jugador,
            eleccion_computadora=eleccion_computadora,
            resultado=resultado,
            ganador_nombre=ganador_nombre
        )
        
        # 3. MOSTRAR RESULTADO
        self.interfaz.mostrar_resultado_ronda(
            self.jugador_humano, 
            self.jugador_computadora,
            ronda_info.eleccion_jugador, 
            ronda_info.eleccion_computadora, 
            ronda_info.resultado
        )
        
        # 4. ACTUALIZAR PUNTUACIÓN
        self._actualizar_puntuacion(ronda_info.resultado)
        
        # 5. MOSTRAR PUNTUACIÓN ACTUAL
        self.interfaz.mostrar_puntuacion_actual(self.jugador_humano, self.jugador_computadora)
        
        return ronda_info
    
    def _obtener_nombre_ganador(self, resultado: ResultadoRonda) -> str:
        """Convierte un resultado a nombre legible del ganador.
        
        Args:
            resultado: El resultado de la ronda
            
        Returns:
            str: Nombre del ganador ("Tú", "Computadora", "Empate")
        """
        nombres = {
            ResultadoRonda.JUGADOR: self.jugador_humano.nombre,
            ResultadoRonda.COMPUTADORA: self.jugador_computadora.nombre,
            ResultadoRonda.EMPATE: "Empate"
        }
        return nombres.get(resultado, "Desconocido")