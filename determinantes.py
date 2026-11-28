import math

class Determinantes:

    def texto_a_numero(self, texto):
        """ Convierte un texto a numero, sino puede lanza un ValueError. Devuelve int
        si el texto es entero, osea exacto, o float si trae decimales"""

        texto = texto.strip().replace(",", ".")
        if "_" in texto:
            raise ValueError("carácter no permitido")
        try:
            return int(texto)
        except ValueError:
            numero = float(texto)          # lanza ValueError si no es número
            if not math.isfinite(numero):  # rechaza "nan" e "inf"
                raise ValueError("número no válido")
            return numero


    def validar_matriz(self, datos):
            """ Revisa que haya nueve campos, no vacios y que sean numericos.
            Devuelve true, "" si todo esta bien, o sino false, mensaje si hay algún error"""

            if len(datos) != 9:
                return False, "Se necesitan exactamente 9 valores."

            for posicion, texto in enumerate(datos):
                fila = posicion // 3 + 1
                columna = posicion % 3 + 1

                if texto.strip() == "":
                    return False, f"El campo de la fila {fila}, columna {columna} está vacío."

                try:
                    self.texto_a_numero(texto)
                except ValueError:
                        return False, (f"El campo de la fila {fila}, columna {columna} "
                               f"no es un número válido: '{texto.strip()}'.")

            return True, ""

    def convertir_matriz(self, datos):
            """Convierte los nueve textos en una matriz 3x3 de números."""
            numeros = [self.texto_a_numero(texto) for texto in datos]
            return [numeros[0:3], numeros[3:6], numeros[6:9]]


        #Regla de Sarrus

    def calcular_productos(self, matriz):
        """Calcula explícitamente los seis productos.
        Devuelve una lista: [P1, P2, P3, S1, S2, S3]."""

        a, b, c = matriz[0]
        d, e, f = matriz[1]
        g, h, i = matriz[2]

        p1 = a * e * i
        p2 = b * f * g
        p3 = c * d * h

        s1 = c * e * g
        s2 = b * d * i
        s3 = a * f * h

        return [p1, p2, p3, s1, s2, s3]

    def sumar_principales(self, productos):
        """Suma los tres productos principales (P1 + P2 + P3)."""
        return productos[0] + productos[1] + productos[2]

    def sumar_secundarias(self, productos):
        """Suma los tres productos secundarios (S1 + S2 + S3)."""
        return productos[3] + productos[4] + productos[5]

    def calcular_determinante(self, matriz):
        """Coordina todo el cálculo y devuelve el diccionario"""
        productos = self.calcular_productos(matriz)
        suma_principal = self.sumar_principales(productos)
        suma_secundaria = self.sumar_secundarias(productos)

        return {

            "productos_principales": productos[0:3],
            "productos_secundarios": productos[3:6],
            "suma_principal": suma_principal,
            "suma_secundaria": suma_secundaria,
            "determinante": suma_principal - suma_secundaria,
    }

        #Prueba

if __name__ == "__main__":

    logica = Determinantes()

    pruebas = [
        ([[2, 1, 3], [4, 5, 6], [7, 8, 9]], -9),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1),
        ([[1, 2, 3], [1, 2, 3], [4, 5, 6]], 0),
        ([[0, 2, 3], [4, 0, 6], [7, 8, 0]], 180),
        ([[-1, 2, 3], [4, -5, 6], [7, 8, -9]], 360),
        ([[1.5, 2, 0], [0, 3, 4], [5, 0, 2]], 49),

        ]

    for matriz, esperado in pruebas:
        obtenido = logica.calcular_determinante(matriz)["determinante"]
        estado = "Ok" if obtenido == esperado else "Falla"
        print(f"{estado} {matriz} -> {obtenido} (esperado {esperado})")

    print("\nValidaciones:")
    print(logica.validar_matriz(["1", "2", "3", "4", "", "6", "7", "8", "9"]))
    print(logica.validar_matriz(["1", "2", "3", "4", "hola", "6", "7", "8", "9"]))
    print(logica.validar_matriz(["1", "2,5", "-3", "4", "0", "6", "7", "8", "9"]))
