class Geometria:
    def __init__(self):
        self.puntos = []
        self.segmentos = []
        self.factor_escala = 1.0

    def agregar_punto(self, x, y):
        if x >= 0 and y >= 0:
            self.puntos.append((x, y))
            return True
        return False

    def agregar_segmento(self, punto1, punto2):
        self.segmentos.append((punto1, punto2))

    def aplicar_escala(self, x, y, factor):
        return (x * factor, y * factor)

    def obtener_puntos(self):
        return list(self.puntos)

    def obtener_segmentos(self):
        return list(self.segmentos)

    def limpiar(self):
        self.puntos = []
        self.segmentos = []

    def establecer_escala(self, factor):
        if factor > 0:
            self.factor_escala = factor
