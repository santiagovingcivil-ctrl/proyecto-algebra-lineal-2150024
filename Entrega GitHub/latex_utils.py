from pylatex import Document, Section, Subsection, Math, Matrix
from pylatex.utils import bold
import numpy as np

def matriz_a_latex(matriz, nombre="A"):
    """Convierte una matriz numpy a formato LaTeX"""
    try:
        if matriz.ndim == 1:
            # Vector
            contenido = " & ".join(map(str, matriz))
            return f"{nombre} = \\begin{{bmatrix}} {contenido} \\end{{bmatrix}}"
        else:
            # Matriz
            filas = []
            for fila in matriz:
                if hasattr(fila, '__iter__'):
                    filas.append(" & ".join(map(str, fila)))
                else:
                    filas.append(str(fila))
            contenido = " \\\\ ".join(filas)
            return f"{nombre} = \\begin{{bmatrix}} {contenido} \\end{{bmatrix}}"
    except Exception as e:
        return f"Error al convertir matriz: {e}"

def paso_gauss_latex(matriz, paso, descripcion):
    """Genera código LaTeX para un paso del método de Gauss"""
    return f"\\textbf{{Paso {paso}:}} {descripcion}\n\n${matriz_a_latex(matriz)}$\n\n"