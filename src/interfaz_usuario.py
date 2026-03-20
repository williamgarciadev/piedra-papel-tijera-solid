"""
Interfaz de usuario - Responsabilidad única: Mostrar información al usuario.

Esta capa maneja SOLO presentación y entrada. Ninguna lógica de negocio.
Todos los métodos son estáticos para enfatizar que no tiene estado.
"""
from .enums import Opcion, ResultadoRonda
from .motor_juego import MotorJuego
from .jugador import Jugador


class InterfazUsuario:
    """Maneja toda la interacción con el usuario.
    
    Responsabilidades:
    - Mostrar mensajes en consola
    - Solicitar y recibir input del usuario
    - Presentar resultados de forma legible
    
    Restricciones:
    - Sin lógica de negocio
    - Sin dependencias del motor o controlador
    - Solo print() e input()
    """
    
    @staticmethod
    def mostrar_bienvenida() -> None:
        """Muestra el mensaje de bienvenida al inicio del juego."""
        print("¡Bienvenido al juego de Piedra, Papel o Tijera!")
        print("¡Veamos quién gana más rondas!")
    
    @staticmethod
    def mostrar_menu() -> None:
        """Muestra el menú de opciones disponibles."""
        print("\n--- PIEDRA, PAPEL O TIJERA ---")
        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")
        print("4. Salir")
    
    @staticmethod
    def mostrar_resultado_ronda(jugador_humano: Jugador, jugador_computadora: Jugador, 
                               eleccion_jugador: Opcion, eleccion_computadora: Opcion, 
                               resultado: ResultadoRonda) -> None:
        """Muestra el resultado de una ronda con opciones y ganador.
        
        Args:
            jugador_humano: Instancia del jugador humano (para obtener nombre)
            jugador_computadora: Instancia del jugador computadora (para obtener nombre)
            eleccion_jugador: Opción elegida por el jugador
            eleccion_computadora: Opción elegida por la computadora
            resultado: Resultado de la ronda (JUGADOR/COMPUTADORA/EMPATE)
        """
        print(f"\n{jugador_humano.nombre} elegiste: {MotorJuego.convertir_opcion_a_texto(eleccion_jugador)}")
        print(f"La {jugador_computadora.nombre.lower()} eligió: {MotorJuego.convertir_opcion_a_texto(eleccion_computadora)}")
        
        # Mensajes específicos según el resultado
        mensajes_resultado = {
            ResultadoRonda.EMPATE: "¡Es un empate! 🤝",
            ResultadoRonda.JUGADOR: "¡Felicidades! ¡Ganaste! 🎉",
            ResultadoRonda.COMPUTADORA: "La computadora ganó esta vez 🤖"
        }
        
        print(mensajes_resultado[resultado])
    
    @staticmethod
    def mostrar_puntuacion_actual(jugador_humano: Jugador, jugador_computadora: Jugador) -> None:
        """Muestra la puntuación actual de ambos jugadores.
        
        Args:
            jugador_humano: Instancia del jugador humano
            jugador_computadora: Instancia del jugador computadora
        """
        print(f"\nPuntuación actual:")
        print(f"{jugador_humano.nombre}: {jugador_humano.puntos} | {jugador_computadora.nombre}: {jugador_computadora.puntos}")
        print("-" * 40)
    
    @staticmethod
    def mostrar_resultado_final(jugador_humano: Jugador, jugador_computadora: Jugador) -> None:
        """Muestra el resultado final del juego.
        
        Args:
            jugador_humano: Instancia del jugador humano
            jugador_computadora: Instancia del jugador computadora
        """
        print(f"\n¡Juego terminado!")
        print(f"Puntuación final:")
        print(f"{jugador_humano.nombre}: {jugador_humano.puntos} | {jugador_computadora.nombre}: {jugador_computadora.puntos}")
        
        # Determinar ganador general
        if jugador_humano.puntos > jugador_computadora.puntos:
            print("¡Felicidades! ¡Eres el ganador general! 🏆")
        elif jugador_computadora.puntos > jugador_humano.puntos:
            print("La computadora ganó más rondas. ¡Mejor suerte la próxima vez! 🤖")
        else:
            print("¡Empate general! ¡Buen juego! 🤝")