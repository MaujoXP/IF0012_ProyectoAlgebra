import tkinter
from tkinter import ttk

from determinantes import Determinantes


class VistaDeterminantes:

    def __init__(self, parent):
        self.parent = parent
        self.logica = Determinantes()
        self.entradas = []
        self.matriz_actual = None

        self.frame = ttk.Frame(parent, padding=10)
        self.frame.pack(fill="both", expand=True)

        self.crear_interfaz()

    #Construccion de la interfaz

    def crear_interfaz(self):

        ttk.Label(
            self.frame,
            text="Determinante 3x3 (regla de Sarrus)",
            font=("Segoe UI", 14, "bold")
        ).pack(pady=(0, 4))

        ttk.Label(
            self.frame,
            text="Escribe los 9 valores (negativos, ceros y decimales)."
        ).pack(pady=(0, 8))

        # Campos de la matriz
        marco_matriz = ttk.Frame(self.frame)
        marco_matriz.pack()

        for fila in range(3):
            for columna in range(3):

                entrada = ttk.Entry(
                    marco_matriz,
                    width=8,
                    justify="center",
                    font=("Segoe UI", 12)
                )

                entrada.grid(row=fila, column=columna, padx=4, pady=4)
                entrada.bind("<Return>", lambda evento: self.calcular())

                self.entradas.append(entrada)

        # Botones
        marco_botones = ttk.Frame(self.frame)
        marco_botones.pack(pady=8)

        ttk.Button(
            marco_botones,
            text="Calcular",
            command=self.calcular
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            marco_botones,
            text="Limpiar",
            command=self.limpiar
        ).grid(row=0, column=1, padx=5)

        # Mensajes
        self.etiqueta_error = ttk.Label(
            self.frame,
            text="",
            foreground="#c0392b"
        )
        self.etiqueta_error.pack()

        self.etiqueta_resultado = ttk.Label(
            self.frame,
            text="",
            font=("Segoe UI", 13, "bold")
        )
        self.etiqueta_resultado.pack(pady=(0, 6))

        # Area del procedimiento
        marco_texto = ttk.Frame(self.frame)
        marco_texto.pack(fill="both", expand=True)

        barra = ttk.Scrollbar(
            marco_texto,
            orient="vertical"
        )

        self.texto = tkinter.Text(
            marco_texto,
            height=16,
            width=60,
            font=("Consolas", 11),
            state="disabled",
            yscrollcommand=barra.set
        )

        barra.config(command=self.texto.yview)

        barra.pack(side="right", fill="y")
        self.texto.pack(side="left", fill="both", expand=True)

        self.entradas[0].focus_set()

    #Obtener los datos
 
    def obtener_datos(self):
        datos = []

        for entrada in self.entradas:
            datos.append(entrada.get())

        return datos


    #Calculo del determinante

    def calcular(self):

        datos = self.obtener_datos()

        valido, mensaje = self.logica.validar_matriz(datos)

        if not valido:
            self.etiqueta_error.config(text=mensaje)
            self.etiqueta_resultado.config(text="")
            self._escribir("", borrar=True)
            self.matriz_actual = None
            return

        self.etiqueta_error.config(text="")

        matriz = self.logica.convertir_matriz(datos)

        resultado = self.logica.calcular_determinante(matriz)

        self.mostrar_matriz(matriz)
        self.mostrar_resultado(resultado)


    #La matriz

    def mostrar_matriz(self, matriz):

        self.matriz_actual = matriz

        textos = []

        for fila in matriz:

            nueva_fila = []

            for numero in fila:
                nueva_fila.append(str(numero))

            textos.append(nueva_fila)

        ancho = 0

        for fila in textos:
            for numero in fila:

                if len(numero) > ancho:
                    ancho = len(numero)

        lineas = ["Matriz ingresada:", ""]

        for fila in textos:

            texto_fila = "  | "

            for numero in fila:
                texto_fila += numero.rjust(ancho) + "  "

            texto_fila += "|"

            lineas.append(texto_fila)

        self._escribir("\n".join(lineas) + "\n\n", borrar=True)


    #Como se van a ver los resultados 

    def mostrar_resultado(self, resultado):

        a, b, c = self.matriz_actual[0]
        d, e, f = self.matriz_actual[1]
        g, h, i = self.matriz_actual[2]

        p1, p2, p3 = resultado["productos_principales"]
        s1, s2, s3 = resultado["productos_secundarios"]

        sp = resultado["suma_principal"]
        ss = resultado["suma_secundaria"]
        det = resultado["determinante"]

        lineas = [

            "Paso 1: diagonales principales (se suman)",

            f"  P1 = {a} x {e} x {i} = {p1}",
            f"  P2 = {b} x {f} x {g} = {p2}",
            f"  P3 = {c} x {d} x {h} = {p3}",

            "",

            "Paso 2: diagonales secundarias (se restan)",

            f"  S1 = {c} x {e} x {g} = {s1}",
            f"  S2 = {b} x {d} x {i} = {s2}",
            f"  S3 = {a} x {f} x {h} = {s3}",

            "",

            "Paso 3: sumas",

            f"  Suma principal = {p1} + {p2} + {p3} = {sp}",
            f"  Suma secundaria = {s1} + {s2} + {s3} = {ss}",

            "",

            "Paso 4: determinante",

            f"  D = {sp} - {ss} = {det}"
        ]

        self._escribir("\n".join(lineas) + "\n")

        self.etiqueta_resultado.config(
            text="Determinante = " + str(det)
        )


    #Limpiar

    def limpiar(self):

        for entrada in self.entradas:
            entrada.delete(0, "end")

        self.etiqueta_error.config(text="")
        self.etiqueta_resultado.config(text="")

        self._escribir("", borrar=True)

        self.matriz_actual = None

        self.entradas[0].focus_set()


    #Los resultados

    def _escribir(self, contenido, borrar=False):

        self.texto.config(state="normal")

        if borrar:
            self.texto.delete("1.0", "end")

        self.texto.insert("end", contenido)

        self.texto.config(state="disabled")

    def dibujar_sarrus(self, matriz):
        pass


# Prueba individual de la interfaz
if __name__ == "__main__":

    raiz = tkinter.Tk()
    raiz.title("Prueba - Determinantes")

    VistaDeterminantes(raiz)

    raiz.mainloop()
