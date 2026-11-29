"""Parte visual del primer cuadrante (responsable: KEYLIN).

Tiene dos paneles (Canvas) lado a lado: el izquierdo es donde se hacen los clics
y el derecho muestra lo mismo pero con el zoom aplicado. No crea otra ventana Tk(),
usa el contenedor (parent) que le pasa interfaz.py.
"""

import tkinter as tk
from tkinter import ttk

from geometria import Geometria


class Visualizador:
    # Medidas fijas del dibujo, en píxeles
    ANCHO = 380
    ALTO = 380
    MARGEN = 35          # espacio entre el borde del canvas y el origen
    ESCALA_BASE = 30     # cuantos píxeles mide 1 unidad (la S de las fórmulas)

    def __init__(self, parent):
        """ Crea el objeto de geometría, calcula en qué
        píxel queda el origen (0, 0) y arma la interfaz."""

        self.parent = parent
        self.geometria = Geometria()
        self.punto_pendiente = None      # primer clic de un segmento, None si no hay
        self.desplazamiento_dibujo = [0, 0]
        self.desplazamiento_zoom = [0, 0]
        self.inicio_arrastre_dibujo = None
        self.ultimo_arrastre_dibujo = None
        self.arrastre_dibujo_activo = False
        self.ultimo_arrastre = None
        # el origen queda abajo a la izquierda del canvas (Ox, Oy)
        self.origen_x = self.MARGEN
        self.origen_y = self.ALTO - self.MARGEN
        self.crear_interfaz()
        self.redibujar()

    def crear_interfaz(self):
        """ Crea los dos canvas, el slider, el selector de modo, el botón de
        limpiar y la etiqueta de mensajes"""

        self.marco = ttk.Frame(self.parent)
        self.marco.pack(fill="both", expand=True)

        paneles = ttk.Frame(self.marco)
        paneles.pack(padx=10, pady=10)

        # panel izquierdo: aquí se hacen los clics (factor 1, sin zoom)
        marco_izq = ttk.LabelFrame(paneles, text="Original (factor 1.0)")
        marco_izq.grid(row=0, column=0, padx=5)
        self.canvas_izq = tk.Canvas(marco_izq, width=self.ANCHO,
                                    height=self.ALTO, bg="white")
        self.canvas_izq.pack()
        self.canvas_izq.configure(cursor="fleur")
        self.canvas_izq.bind("<ButtonPress-1>", self.iniciar_arrastre_dibujo)
        self.canvas_izq.bind("<B1-Motion>", self.desplazar_plano_dibujo)
        self.canvas_izq.bind("<ButtonRelease-1>", self.finalizar_interaccion_dibujo)
        ttk.Label(marco_izq, text="Clic para dibujar; arrastra para recorrer el plano").pack()

        # panel derecho: la misma figura pero con el zoom del slider
        marco_der = ttk.LabelFrame(paneles, text="Con zoom")
        marco_der.grid(row=0, column=1, padx=5)
        self.canvas_der = tk.Canvas(marco_der, width=self.ANCHO,
                                    height=self.ALTO, bg="white")
        self.canvas_der.pack()
        self.canvas_der.configure(cursor="fleur")
        self.canvas_der.bind("<ButtonPress-1>", self.iniciar_arrastre)
        self.canvas_der.bind("<B1-Motion>", self.desplazar_vista)
        self.canvas_der.bind("<ButtonRelease-1>", self.finalizar_arrastre)
        ttk.Label(marco_der, text="Arrastra para desplazar la vista").pack()

        # los controles van debajo del panel izquierdo (fila 1, columna 0),
        # como pide el enunciado, una fila para el zoom y otra para modo y limpiar
        controles = ttk.Frame(paneles)
        controles.grid(row=1, column=0, padx=5, pady=(8, 0), sticky="w")
        fila_zoom = ttk.Frame(controles)
        fila_zoom.pack(fill="x")
        fila_modo = ttk.Frame(controles)
        fila_modo.pack(fill="x", pady=(6, 0))

        # etiqueta para avisarle cosas al usuario (se crea antes del slider porque
        # el slider llama a cambiar_zoom apenas se le pone un valor)
        self.etiqueta_estado = ttk.Label(
            self.marco, text="Modo punto: cada clic crea un punto.")
        self.etiqueta_estado.pack(pady=(0, 5))

        # slider del zoom: va de 50 a 300 y después se divide entre 100
        ttk.Label(fila_zoom, text="Zoom:").pack(side="left")
        self.etiqueta_escala = ttk.Label(fila_zoom, text="Escala: 1.00")
        self.slider = ttk.Scale(fila_zoom, from_=50, to=300, orient="horizontal",
                                length=200, command=self.cambiar_zoom)
        self.slider.pack(side="left", padx=8)
        self.etiqueta_escala.pack(side="left")

        # selector de modo: Punto (un clic = un punto) o Segmento (dos clics)
        self.modo = tk.StringVar(value="punto")
        ttk.Label(fila_modo, text="Modo:").pack(side="left", padx=(0, 5))
        ttk.Radiobutton(fila_modo, text="Punto", variable=self.modo,
                        value="punto", command=self.cambiar_modo).pack(side="left")
        ttk.Radiobutton(fila_modo, text="Segmento", variable=self.modo,
                        value="segmento", command=self.cambiar_modo).pack(side="left")
        ttk.Button(fila_modo, text="Centrar vistas",
                   command=self.centrar_vista).pack(side="left", padx=(8, 0))
        ttk.Button(fila_modo, text="Limpiar",
                   command=self.limpiar_dibujo).pack(side="right")

        self.slider.set(100)     # 100 / 100 = factor 1.0, o sea sin zoom

    def convertir_a_coordenadas(self, event):
        """ Pasa el clic de píxeles a coordenadas matemáticas con las fórmulas
        x = (X - Ox) / S   y   y = (Oy - Y) / S, teniendo en cuenta el
        desplazamiento del plano. Se redondea a 2 decimales."""

        ox = self.origen_x + self.desplazamiento_dibujo[0]
        oy = self.origen_y + self.desplazamiento_dibujo[1]
        x = (event.x - ox) / self.ESCALA_BASE
        y = (oy - event.y) / self.ESCALA_BASE     # en pantalla la Y crece hacia abajo
        return (round(x, 2), round(y, 2))

    def convertir_a_pantalla(self, x, y, factor, desplazamiento=(0, 0)):
        """ Pasa un punto matemático a píxeles aplicando primero el factor de escala:
        X = Ox + (x*k)*S   y   Y = Oy - (y*k)*S. La Y se resta porque en pantalla
        el eje Y va hacia abajo. El desplazamiento solo mueve la vista, no los datos."""

        xe, ye = self.geometria.aplicar_escala(x, y, factor)   # la escala la hace geometria
        X = self.origen_x + xe * self.ESCALA_BASE + desplazamiento[0]
        Y = self.origen_y - ye * self.ESCALA_BASE + desplazamiento[1]
        return (X, Y)

    def iniciar_arrastre(self, event):
        """Guarda la posición inicial para desplazar el panel derecho."""
        self.ultimo_arrastre = (event.x, event.y)

    def desplazar_vista(self, event):
        """Mueve la vista ampliada sin modificar las coordenadas geométricas."""
        if self.ultimo_arrastre is None:
            return
        anterior_x, anterior_y = self.ultimo_arrastre
        self.desplazamiento_zoom[0] += event.x - anterior_x
        self.desplazamiento_zoom[1] += event.y - anterior_y
        self.ultimo_arrastre = (event.x, event.y)
        self.redibujar()

    def finalizar_arrastre(self, event):
        self.ultimo_arrastre = None

    def centrar_vista(self):
        """Restaura la posición de ambos paneles sin cambiar el zoom."""
        self.desplazamiento_dibujo = [0, 0]
        self.desplazamiento_zoom = [0, 0]
        self.inicio_arrastre_dibujo = None
        self.ultimo_arrastre_dibujo = None
        self.arrastre_dibujo_activo = False
        self.ultimo_arrastre = None
        self.redibujar()

    def iniciar_arrastre_dibujo(self, event):
        """Inicia un gesto que al soltarse será un clic o un desplazamiento."""
        self.inicio_arrastre_dibujo = (event.x, event.y)
        self.ultimo_arrastre_dibujo = (event.x, event.y)
        self.arrastre_dibujo_activo = False

    def desplazar_plano_dibujo(self, event):
        """Desplaza el plano izquierdo sin modificar los puntos guardados."""
        if self.ultimo_arrastre_dibujo is None:
            return

        inicio_x, inicio_y = self.inicio_arrastre_dibujo
        if (not self.arrastre_dibujo_activo
                and abs(event.x - inicio_x) < 3
                and abs(event.y - inicio_y) < 3):
            return

        anterior_x, anterior_y = self.ultimo_arrastre_dibujo
        self.desplazamiento_dibujo[0] += event.x - anterior_x
        self.desplazamiento_dibujo[1] += event.y - anterior_y
        self.ultimo_arrastre_dibujo = (event.x, event.y)
        self.arrastre_dibujo_activo = True
        self.redibujar()

    def finalizar_interaccion_dibujo(self, event):
        """Registra un punto al soltar si el gesto no desplazó el plano."""
        if not self.arrastre_dibujo_activo:
            self.registrar_clic(event)
        self.inicio_arrastre_dibujo = None
        self.ultimo_arrastre_dibujo = None
        self.arrastre_dibujo_activo = False

    def registrar_clic(self, event):
        """ Se ejecuta cada vez que se hace clic en el panel izquierdo. Convierte
        el clic, lo guarda si está en el primer cuadrante y redibuja."""

        x, y = self.convertir_a_coordenadas(event)
        if not self.geometria.agregar_punto(x, y):
            # el clic cayó fuera del primer cuadrante, no se guarda nada
            self.etiqueta_estado.config(
                text="Clic fuera del primer cuadrante: no se registró.")
            return
        if self.modo.get() == "segmento":
            self.gestionar_segmento((x, y))
        else:
            self.etiqueta_estado.config(text=f"Punto {(x, y)} agregado.")
        self.redibujar()

    def cambiar_modo(self):
        """ Se ejecuta al cambiar entre Punto y Segmento. Descarta el punto
        pendiente (si había uno) y actualiza el mensaje."""

        self.punto_pendiente = None
        if self.modo.get() == "segmento":
            texto = "Modo segmento: haz clic en dos puntos."
        else:
            texto = "Modo punto: cada clic crea un punto."
        self.etiqueta_estado.config(text=texto)

    def gestionar_segmento(self, punto):
        """ Maneja los dos clics de un segmento: el primero se guarda como punto
        pendiente y el segundo cierra el segmento y reinicia el estado."""

        if self.punto_pendiente is None:
            # primer clic: solo guardamos el punto inicial
            self.punto_pendiente = punto
            self.etiqueta_estado.config(
                text=f"Punto {punto} guardado. Haz clic en el segundo extremo.")
        else:
            # segundo clic: ya tenemos los dos extremos, se crea el segmento
            self.geometria.agregar_segmento(self.punto_pendiente, punto)
            self.punto_pendiente = None
            self.etiqueta_estado.config(text="Segmento creado.")

    def dibujar_ejes(self, canvas, factor=1.0, desplazamiento=(0, 0)):
        """ Dibuja la cuadrícula, los números y los ejes. Con zoom la cuadrícula
        también se escala, así 1 unidad mide S*factor píxeles."""

        ox = self.origen_x + desplazamiento[0]
        oy = self.origen_y + desplazamiento[1]
        s = self.ESCALA_BASE * factor
        paso = 1 if s >= 24 else 2     # si las unidades quedan muy juntas, un número sí y uno no

        # líneas y números del eje X
        n = 1
        while ox + n * s <= self.ANCHO - 8:
            X = ox + n * s
            canvas.create_line(X, oy, X, 8, fill="#e3e3e3")
            if n % paso == 0:
                canvas.create_text(X, oy + 12, text=str(n), font=("Arial", 8))
            n += 1

        # líneas y números del eje Y
        n = 1
        while oy - n * s >= 8:
            Y = oy - n * s
            canvas.create_line(ox, Y, self.ANCHO - 8, Y, fill="#e3e3e3")
            if n % paso == 0:
                canvas.create_text(ox - 12, Y, text=str(n), font=("Arial", 8))
            n += 1

        # los dos ejes con flecha y la letra O del origen
        canvas.create_line(ox, oy, self.ANCHO - 5, oy, width=2, arrow=tk.LAST)
        canvas.create_line(ox, oy, ox, 5, width=2, arrow=tk.LAST)
        canvas.create_text(ox - 10, oy + 12, text="O", font=("Arial", 9, "bold"))

    def dibujar_puntos(self, canvas, puntos, factor, desplazamiento=(0, 0)):
        """ Recorre la lista de puntos y dibuja cada uno como un círculo rojo con
        sus coordenadas originales al lado."""

        for (x, y) in puntos:
            X, Y = self.convertir_a_pantalla(x, y, factor, desplazamiento)
            canvas.create_oval(X - 4, Y - 4, X + 4, Y + 4,
                               fill="red", outline="darkred")
            canvas.create_text(X + 8, Y - 10,
                               text=f"({x:g}, {y:g})",
                               font=("Arial", 8), anchor="w")

    def dibujar_segmentos(self, canvas, segmentos, factor, desplazamiento=(0, 0)):
        """ Recorre la lista de segmentos y dibuja cada uno como una línea azul
        entre sus dos extremos."""

        for (p1, p2) in segmentos:
            X1, Y1 = self.convertir_a_pantalla(
                p1[0], p1[1], factor, desplazamiento)
            X2, Y2 = self.convertir_a_pantalla(
                p2[0], p2[1], factor, desplazamiento)
            canvas.create_line(X1, Y1, X2, Y2, fill="blue", width=2)

    def redibujar(self):
        """ Borra los dos canvas y los vuelve a dibujar con las mismas listas,
        el izquierdo con factor 1 y el derecho con el factor del slider. Así los
        dos paneles siempre quedan sincronizados."""

        puntos = self.geometria.obtener_puntos()
        segmentos = self.geometria.obtener_segmentos()
        paneles = [(self.canvas_izq, 1.0,
                    tuple(self.desplazamiento_dibujo)),
                   (self.canvas_der, self.geometria.factor_escala,
                    tuple(self.desplazamiento_zoom))]
        for canvas, factor, desplazamiento in paneles:
            canvas.delete("all")
            self.dibujar_ejes(canvas, factor, desplazamiento)
            self.dibujar_segmentos(
                canvas, segmentos, factor, desplazamiento)   # primero las líneas
            self.dibujar_puntos(
                canvas, puntos, factor, desplazamiento)       # los puntos van encima

    def cambiar_zoom(self, valor):
        """ Se ejecuta cuando se mueve el slider. El valor llega como texto entre
        50 y 300, se divide entre 100 para tener el factor (0.5 a 3.0)."""

        factor = float(valor) / 100
        self.geometria.establecer_escala(factor)
        self.etiqueta_escala.config(text=f"Escala: {factor:.2f}")
        self.redibujar()

    def limpiar_dibujo(self):
        """ Borra todos los puntos y segmentos, descarta el punto pendiente y
        redibuja los paneles vacíos."""

        self.geometria.limpiar()
        self.punto_pendiente = None
        self.etiqueta_estado.config(text="Dibujo limpiado.")
        self.redibujar()
