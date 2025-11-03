#!/usr/bin/env python3
"""
Punto de entrada principal para el juego de Piedra, Papel o Tijera.
Refactorizado siguiendo principios SOLID y código limpio.
"""

from src.controlador_juego import ControladorJuego

def main():
    """Función principal que inicia el juego."""
    juego = ControladorJuego()
    juego.iniciar_juego()

if __name__ == "__main__":
    main()