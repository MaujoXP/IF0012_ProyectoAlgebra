import tkinter as tk
from tkinter import ttk

from geometria import Geometria


class Visualizador:
    ANCHO = 380
    ALTO = 380
    MARGEN = 35
    ESCALA_BASE = 30

    def __init__(self, parent):
        self.parent = parent
        self.geometria = Geometria()
        self.punto_pendiente = None
        self.origen_x = self.MARGEN
        self.origen_y = self.ALTO - self.MARGEN
        self.crear_interfaz()
        self.redibujar()

    def crear_interfaz(self):
        self.marco = ttk.Frame(self.parent)
        self.marco.pack(fill="both", expand=True)

        paneles = ttk.Frame(self.marco)
        paneles.pack(padx=10, pady=10)

        marco_izq = ttk.LabelFrame(paneles, text="Original (factor 1.0)")
        marco_izq.grid(row=0, column=0, padx=5)
        self.canvas_izq = tk.Canvas(marco_izq, width=self.ANCHO,
                                    height=self.ALTO, bg="white")
        self.canvas_izq.pack()
        self.canvas_izq.bind("<Button-1>", self.registrar_clic)

        marco_der = ttk.LabelFrame(paneles, text="Escalada")
        marco_der.grid(row=0, column=1, padx=5)
        self.canvas_der = tk.Canvas(marco_der, width=self.ANCHO,
                                    height=self.ALTO, bg="white")
        self.canvas_der.pack()

        controles = ttk.Frame(self.marco)
        controles.pack(fill="x", padx=10)

        self.etiqueta_estado = ttk.Label(
            self.marco, text="Haz clic en el panel izquierdo para crear puntos.")
        self.etiqueta_estado.pack(pady=(5, 0))

        ttk.Label(controles, text="Zoom:").pack(side="left")
        self.etiqueta_escala = ttk.Label(controles, text="Escala: 1.00")

        self.slider = ttk.Scale(controles, from_=50, to=300, orient="horizontal",
                                length=300, command=self.cambiar_zoom)
        self.slider.pack(side="left", padx=10)
        self.etiqueta_escala.pack(side="left", padx=10)
        self.slider.set(100)

        ttk.Button(controles, text="Limpiar",
                   command=self.limpiar_dibujo).pack(side="right")

    def convertir_a_coordenadas(self, event):
        x = (event.x - self.origen_x) / self.ESCALA_BASE
        y = (self.origen_y - event.y) / self.ESCALA_BASE
        return (round(x, 2), round(y, 2))

    def convertir_a_pantalla(self, x, y, factor):
        X = self.origen_x + (x * factor) * self.ESCALA_BASE
        Y = self.origen_y - (y * factor) * self.ESCALA_BASE
        return (X, Y)

    def registrar_clic(self, event):
        x, y = self.convertir_a_coordenadas(event)
        if not self.geometria.agregar_punto(x, y):
            self.etiqueta_estado.config(
                text="Clic fuera del primer cuadrante: no se registró.")
            return
        self.gestionar_segmento((x, y))
        self.redibujar()

    def gestionar_segmento(self, punto):
        if self.punto_pendiente is None:
            self.punto_pendiente = punto
            self.etiqueta_estado.config(
                text=f"Punto {punto} guardado. Haz clic en el segundo extremo.")
        else:
            self.geometria.agregar_segmento(self.punto_pendiente, punto)
            self.punto_pendiente = None
            self.etiqueta_estado.config(text="Segmento creado.")

    def dibujar_ejes(self, canvas):
        ox, oy, s = self.origen_x, self.origen_y, self.ESCALA_BASE

        n = 1
        while ox + n * s <= self.ANCHO - 8:
            X = ox + n * s
            canvas.create_line(X, oy, X, 8, fill="#e3e3e3")
            canvas.create_text(X, oy + 12, text=str(n), font=("Arial", 8))
            n += 1

        n = 1
        while oy - n * s >= 8:
            Y = oy - n * s
            canvas.create_line(ox, Y, self.ANCHO - 8, Y, fill="#e3e3e3")
            canvas.create_text(ox - 12, Y, text=str(n), font=("Arial", 8))
            n += 1

        canvas.create_line(ox, oy, self.ANCHO - 5, oy, width=2, arrow=tk.LAST)
        canvas.create_line(ox, oy, ox, 5, width=2, arrow=tk.LAST)
        canvas.create_text(ox - 10, oy + 12, text="O", font=("Arial", 9, "bold"))

    def dibujar_puntos(self, canvas, puntos, factor):
        for (x, y) in puntos:
            X, Y = self.convertir_a_pantalla(x, y, factor)
            canvas.create_oval(X - 4, Y - 4, X + 4, Y + 4,
                               fill="red", outline="darkred")
            xe, ye = self.geometria.aplicar_escala(x, y, factor)
            canvas.create_text(X + 8, Y - 10,
                               text=f"({round(xe, 2):g}, {round(ye, 2):g})",
                               font=("Arial", 8), anchor="w")

    def dibujar_segmentos(self, canvas, segmentos, factor):
        for (p1, p2) in segmentos:
            X1, Y1 = self.convertir_a_pantalla(p1[0], p1[1], factor)
            X2, Y2 = self.convertir_a_pantalla(p2[0], p2[1], factor)
            canvas.create_line(X1, Y1, X2, Y2, fill="blue", width=2)

    def redibujar(self):
        puntos = self.geometria.obtener_puntos()
        segmentos = self.geometria.obtener_segmentos()
        paneles = [(self.canvas_izq, 1.0),
                   (self.canvas_der, self.geometria.factor_escala)]
        for canvas, factor in paneles:
            canvas.delete("all")
            self.dibujar_ejes(canvas)
            self.dibujar_segmentos(canvas, segmentos, factor)
            self.dibujar_puntos(canvas, puntos, factor)

    def cambiar_zoom(self, valor):
        factor = float(valor) / 100
        self.geometria.establecer_escala(factor)
        self.etiqueta_escala.config(text=f"Escala: {factor:.2f}")
        self.redibujar()

    def limpiar_dibujo(self):
        self.geometria.limpiar()
        self.punto_pendiente = None
        self.etiqueta_estado.config(text="Dibujo limpiado.")
        self.redibujar()


if __name__ == "__main__":
    raiz = tk.Tk()
    raiz.title("Prueba del visualizador")
    Visualizador(raiz)
    raiz.mainloop()
