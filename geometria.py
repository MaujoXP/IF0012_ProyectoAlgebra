"""Lógica geométrica del visualizador (responsable: KEYLIN).

Aquí solo se guardan los datos y se hace la matemática de la escala.
No hay nada de Tkinter ni de dibujo, eso va en visualizador.py.

Un punto es una tupla (x, y) y un segmento es ((x1, y1), (x2, y2)).
"""


class Geometria:

    def __init__(self):
        """ Crea las listas vacías donde se van guardando los puntos y los segmentos,
        y deja el factor de escala en 1.0 (osea sin zoom)."""

        self.puntos = []
        self.segmentos = []
        self.factor_escala = 1.0

    def agregar_punto(self, x, y):
        """ Guarda el punto solo si está en el primer cuadrante (x y y mayores o
        iguales a 0). Devuelve True si lo guardó o False si lo rechazó."""

        if x >= 0 and y >= 0:
            self.puntos.append((x, y))
            return True
        return False

    def agregar_segmento(self, punto1, punto2):
        """ Guarda un segmento con sus dos extremos, cada extremo es un punto (x, y)."""

        self.segmentos.append((punto1, punto2))

    def aplicar_escala(self, x, y, factor):
        """ Multiplica x y y por el factor y devuelve el punto nuevo. No modifica
        el punto original, solo devuelve uno nuevo."""

        return (x * factor, y * factor)

    def obtener_puntos(self):
        """ Devuelve una copia de la lista de puntos para que nadie la modifique
        por error desde afuera."""

        return list(self.puntos)

    def obtener_segmentos(self):
        """ Devuelve una copia de la lista de segmentos."""

        return list(self.segmentos)

    def limpiar(self):
        """ Borra todos los puntos y segmentos dejando las listas vacías."""

        self.puntos = []
        self.segmentos = []

    def establecer_escala(self, factor):
        """ Cambia el factor de escala, pero solo si es positivo (un factor de 0
        o negativo no tiene sentido para un zoom)."""

        if factor > 0:
            self.factor_escala = factor
