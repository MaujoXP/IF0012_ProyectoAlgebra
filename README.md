# Proyecto IF0012 - Álgebra Lineal

## Descripción

Aplicación de escritorio desarrollada en Python como parte del proyecto del curso IF0012. El programa integra herramientas de visualización geométrica en un plano cartesiano y cálculo de determinantes de matrices de orden 3x3.

La aplicación permite representar puntos y segmentos en el primer cuadrante del plano cartesiano, visualizar transformaciones de escala y calcular determinantes mediante la regla de Sarrus, mostrando el procedimiento utilizado para obtener el resultado.

## Funcionalidades

### Visualizador geométrico
- Representación de puntos en el primer cuadrante del plano cartesiano.
- Creación y visualización de segmentos entre puntos.
- Desplazamiento del panel de dibujo para acceder a coordenadas mayores.
- Aplicación de transformaciones de escala.
- Visualización simultánea de los elementos originales y transformados.
- Ajuste de escala mediante un control deslizante.
- Desplazamiento de ambos paneles mediante arrastre.
- Limpieza del área de visualización.

### Calculadora de determinantes
- Ingreso de matrices de orden 3x3.
- Validación de los valores ingresados.
- Cálculo de determinantes mediante la regla de Sarrus.
- Visualización de los productos diagonales principales y secundarios.
- Presentación del procedimiento y resultado final.

## Tecnologías utilizadas

- **Python:** Lenguaje de programación utilizado para el desarrollo.
- **Tkinter:** Biblioteca utilizada para la creación de la interfaz gráfica.
- **ttk:** Componentes gráficos adicionales de Tkinter.
- **Canvas:** Componente utilizado para la representación gráfica del plano cartesiano y los elementos geométricos.

## Estructura del proyecto

```text
IF0012_Proyecto/
│
├── main.py
├── interfaz.py
├── geometria.py
├── visualizador.py
├── determinantes.py
├── vista_determinantes.py
└── README.md
```

| Archivo | Descripción |
|---|---|
| `main.py` | Punto de entrada de la aplicación. |
| `interfaz.py` | Configuración de la ventana principal y organización de las funcionalidades. |
| `geometria.py` | Gestión de puntos, segmentos y transformaciones geométricas. |
| `visualizador.py` | Interfaz y representación gráfica del plano cartesiano. |
| `determinantes.py` | Validación y cálculo de determinantes mediante la regla de Sarrus. |
| `vista_determinantes.py` | Interfaz de ingreso de matrices y presentación de resultados. |
| `README.md` | Documentación general del proyecto. |

## Requisitos

- Python 3.10 o superior.
- Tkinter, incluido normalmente en las instalaciones estándar de Python.

No se requiere la instalación de bibliotecas matemáticas externas para las funcionalidades principales del programa.

## Ejecución

1. Descargar o clonar el repositorio.
2. Abrir una terminal en la carpeta raíz del proyecto.
3. Ejecutar el siguiente comando:

```bash
python main.py
```

Si `tkinter` no está instalado: en Windows y macOS viene con el instalador oficial
de Python; en Ubuntu/Debian use `sudo apt install python3-tk`.

## Módulos

- **Aplicacion (`interfaz.py`)**: crea la única raíz `Tk()`, un `ttk.Notebook` con
  dos pestañas e instancia `Visualizador(parent)` y `VistaDeterminantes(parent)`.
  No manipula los datos de esos componentes.
- **Geometria / Visualizador**: guarda los datos originales (no se mutan al hacer
  zoom). El plano del panel izquierdo se puede arrastrar para dibujar en
  coordenadas mayores; el panel derecho también se puede arrastrar para recorrer
  la vista ampliada. «Centrar vistas» restaura ambos paneles sin cambiar el zoom.
- **Determinantes / VistaDeterminantes**: la lógica devuelve un diccionario con
  productos, sumas y determinante; la vista solo lo muestra.

## Pruebas

Pruebas manuales acordadas (ver sección 10 del plan técnico):

- Visualizador: (2,3) con k=2 → (4,6); dos clics crean segmento; agregar no borra
  anteriores; zoom 0.5/1.0/2.0; clic fuera del primer cuadrante no registra; limpiar
  vacía listas y paneles.
- Determinantes: `[[2,1,3],[4,5,6],[7,8,9]]` → -9; identidad → 1; filas iguales → 0;
  `[[0,2,3],[4,0,6],[7,8,0]]` → 180; `[[-1,2,3],[4,-5,6],[7,8,-9]]` → 360;
  `[[1.5,2,0],[0,3,4],[5,0,2]]` → 49; campo vacío y texto inválido muestran mensaje.
- Integración: ambas pestañas, redimensionado de la ventana y ejecución desde `main.py`.

## Entrega

Domingo 29 de noviembre de 2026, 3:00 p. m.

## Integrantes

- Mauricio
- Keylin
- Letyavi

## Curso

IF0012 - Álgebra Lineal

**Proyecto académico.**
