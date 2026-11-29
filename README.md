# Proyecto de Álgebra Lineal

**Curso:** IF0012

## Descripción

Aplicación de escritorio desarrollada en Python para explorar conceptos de
álgebra lineal mediante un visualizador geométrico bidimensional y una
calculadora de determinantes de matrices 3 × 3.

## Componentes

### Visualizador geométrico 2D

Permite representar puntos y segmentos en el primer cuadrante del plano
cartesiano. El panel de dibujo y el panel de visualización muestran los mismos
elementos; el segundo aplica la escala seleccionada.

- Haz clic en el panel izquierdo para colocar puntos. En modo segmento, dos
  clics definen sus extremos.
- Arrastra el panel izquierdo para recorrer el plano y acceder a coordenadas
  mayores.
- Usa el control deslizante para cambiar la escala. Arrastra el panel derecho
  para recorrer la vista ampliada.
- «Centrar vistas» restaura la posición de ambos paneles y «Limpiar» elimina
  los elementos dibujados.

La transformación de escala aplicada a cada punto es
$(x, y) \mapsto (kx, ky)$, donde $k$ es el factor seleccionado.

### Calculadora de determinantes

Recibe los nueve valores de una matriz de orden 3 × 3, valida la entrada y
presenta un diagrama de la regla de Sarrus, el procedimiento paso a paso y el
resultado. Los productos, las sumas y la resta final se implementan directamente
en el proyecto:

$$
\det(A) = aei + bfg + cdh - ceg - bdi - afh
$$

## Ejecución

Se requiere Python 3.10 o superior con Tkinter disponible. Desde la carpeta del
proyecto, ejecuta:

```bash
python main.py
```

## Archivos principales

- `main.py`: inicia la aplicación.
- `interfaz.py`: organiza las pestañas de la interfaz.
- `geometria.py` y `visualizador.py`: gestionan y muestran los elementos
  geométricos y su transformación de escala.
- `determinantes.py` y `vista_determinantes.py`: calculan y presentan el
  procedimiento de Sarrus.
