import random

def mostrar_opciones():
    print("\n--- PIEDRA, PAPEL O TIJERA ---")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir")

def obtener_eleccion_jugador():
    while True:
        try:
            eleccion = int(input("\nElige tu opción (1-4): "))
            if eleccion in [1, 2, 3, 4]:
                return eleccion
            else:
                print("Por favor, elige una opción válida (1-4)")
        except ValueError:
            print("Por favor, ingresa un número válido")

def obtener_eleccion_computadora():
    return random.randint(1, 3)

def convertir_a_texto(eleccion):
    opciones = {1: "Piedra", 2: "Papel", 3: "Tijera"}
    return opciones[eleccion]

def determinar_ganador(jugador, computadora):
    if jugador == computadora:
        return "Empate"
    elif (jugador == 1 and computadora == 3) or \
         (jugador == 2 and computadora == 1) or \
         (jugador == 3 and computadora == 2):
        return "Jugador"
    else:
        return "Computadora"

def mostrar_resultado(jugador, computadora, ganador):
    print(f"\nTú elegiste: {convertir_a_texto(jugador)}")
    print(f"La computadora eligió: {convertir_a_texto(computadora)}")
    
    if ganador == "Empate":
        print("¡Es un empate! 🤝")
    elif ganador == "Jugador":
        print("¡Felicidades! ¡Ganaste! 🎉")
    else:
        print("La computadora ganó esta vez 🤖")

def jugar():
    puntos_jugador = 0
    puntos_computadora = 0
    
    print("¡Bienvenido al juego de Piedra, Papel o Tijera!")
    print("¡Veamos quién gana más rondas!")
    
    while True:
        mostrar_opciones()
        eleccion_jugador = obtener_eleccion_jugador()
        
        if eleccion_jugador == 4:
            break
            
        eleccion_computadora = obtener_eleccion_computadora()
        ganador = determinar_ganador(eleccion_jugador, eleccion_computadora)
        
        mostrar_resultado(eleccion_jugador, eleccion_computadora, ganador)
        
        if ganador == "Jugador":
            puntos_jugador += 1
        elif ganador == "Computadora":
            puntos_computadora += 1
            
        print(f"\nPuntuación actual:")
        print(f"Tú: {puntos_jugador} | Computadora: {puntos_computadora}")
        print("-" * 40)
    
    print(f"\n¡Juego terminado!")
    print(f"Puntuación final:")
    print(f"Tú: {puntos_jugador} | Computadora: {puntos_computadora}")
    
    if puntos_jugador > puntos_computadora:
        print("¡Felicidades! ¡Eres el ganador general! 🏆")
    elif puntos_computadora > puntos_jugador:
        print("La computadora ganó más rondas. ¡Mejor suerte la próxima vez! 🤖")
    else:
        print("¡Empate general! ¡Buen juego! 🤝")

if __name__ == "__main__":
    jugar()