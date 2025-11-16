from generadores import *
from operaciones import determinante_gauss, matriz_inversa_pasos
from latex_utils import matriz_a_latex
from pylatex import Document, Section, Subsection, Package
from pylatex.utils import NoEscape
import numpy as np
import os
import subprocess

def compilar_con_pdflatex(archivo_tex):
    """Intenta compilar el archivo .tex usando pdflatex directamente"""
    try:
        # Usar pdflatex directamente en lugar de latexmk
        comando = ['pdflatex', '-interaction=nonstopmode', archivo_tex]
        resultado = subprocess.run(comando, capture_output=True, text=True, cwd=os.getcwd())
        
        if resultado.returncode == 0:
            print("✅ PDF compilado exitosamente con pdflatex!")
            return True
        else:
            print(f"⚠️ pdflatex encontró errores: {resultado.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error al ejecutar pdflatex: {e}")
        return False

def generar_reporte_completo():
    """Genera un reporte completo con todos los tipos de matrices y operaciones"""
    
    print("🚀 Iniciando generación de reporte...")
    
    # Crear documento principal
    doc = Document(documentclass='article', document_options=['a4paper', '12pt'])
    
    # Agregar paquetes LaTeX necesarios
    doc.packages.append(Package('amsmath'))
    doc.packages.append(Package('amsfonts'))
    doc.packages.append(Package('amssymb'))
    doc.packages.append(Package('geometry', options=['margin=2cm']))
    
    # Título del documento
    doc.preamble.append(NoEscape('\\title{Reporte de Álgebra Lineal \\\\ \\large Generado con PyLaTeX}'))
    doc.preamble.append(NoEscape('\\author{Estudiante - 2150024}'))
    doc.preamble.append(NoEscape('\\date{\\today}'))
    doc.append(NoEscape('\\maketitle'))
    
    # Resumen ejecutivo
    with doc.create(Section('Resumen')):
        doc.append("Este reporte fue generado automáticamente usando Python 3.13, PyLaTeX y NumPy. ")
        doc.append("Contiene ejemplos de diferentes tipos de matrices y operaciones algebraicas lineales.")
        doc.append(NoEscape("\\subsection*{Objetivos}"))
        doc.append("- Generar matrices aleatorias de diferentes tipos")
        doc.append("- Calcular determinantes usando el método de Gauss")
        doc.append("- Calcular matrices inversas paso a paso")
    
    # Sección 1: Tipos de matrices
    with doc.create(Section('Tipos de Matrices')):
        print("📊 Generando matrices aleatorias...")
        
        doc.append("A continuación se presentan diferentes tipos de matrices generadas aleatoriamente:")
        
        # Generar diferentes tipos de matrices
        tipos_matrices = [
            ("1. Matriz Fila", matriz_fila(), "M_{1 \\times 3}"),
            ("2. Matriz Columna", matriz_columna(), "M_{3 \\times 1}"),
            ("3. Matriz Cuadrada", matriz_cuadrada(3), "M_{3 \\times 3}"),
            ("4. Matriz Rectangular", matriz_rectangular(2, 3), "M_{2 \\times 3}"),
            ("5. Matriz Diagonal", matriz_diagonal(3), "D_{3 \\times 3}"),
            ("6. Matriz Triangular Superior", matriz_triangular_superior(3), "T_{superior}"),
            ("7. Matriz Triangular Inferior", matriz_triangular_inferior(3), "T_{inferior}"),
            ("8. Matriz Identidad", matriz_identidad(3), "I_3"),
            ("9. Matriz Nula", matriz_nula(3, 3), "0_{3 \\times 3}")
        ]
        
        for nombre, matriz, simbolo in tipos_matrices:
            with doc.create(Subsection(nombre)):
                doc.append(NoEscape(f"\\textbf{{{simbolo}:}}"))
                doc.append(NoEscape(matriz_a_latex(matriz, "")))
    
    # Sección 2: Cálculo de determinantes
    with doc.create(Section('Cálculo de Determinantes')):
        print("🧮 Calculando determinantes...")
        
        doc.append("El determinante se calcula usando el método de eliminación gaussiana:")
        
        # Crear una matriz no singular para el ejemplo
        matriz_ejemplo = matriz_cuadrada(3)
        # Asegurar que no sea singular añadiendo la identidad
        for i in range(3):
            matriz_ejemplo[i, i] += 5
        
        det, pasos = determinante_gauss(matriz_ejemplo)
        
        with doc.create(Subsection('Matriz de Ejemplo')):
            doc.append(NoEscape(matriz_a_latex(matriz_ejemplo, "A")))
        
        with doc.create(Subsection('Procedimiento Paso a Paso')):
            for i, paso in enumerate(pasos):
                doc.append(NoEscape(paso))
    
    # Sección 3: Cálculo de matriz inversa
    with doc.create(Section('Cálculo de Matriz Inversa')):
        print("🔄 Calculando matriz inversa...")
        
        doc.append("La matriz inversa se calcula usando el método de Gauss-Jordan:")
        
        # Usar una matriz diferente para el ejemplo de inversa
        matriz_inversa_ejemplo = matriz_cuadrada(3)
        for i in range(3):
            matriz_inversa_ejemplo[i, i] += 8  # Hacerla no singular
        
        try:
            inversa, pasos = matriz_inversa_pasos(matriz_inversa_ejemplo)
            
            with doc.create(Subsection('Matriz de Ejemplo')):
                doc.append(NoEscape(matriz_a_latex(matriz_inversa_ejemplo, "B")))
            
            with doc.create(Subsection('Procedimiento de Cálculo')):
                for paso in pasos:
                    doc.append(NoEscape(paso))
                    
        except Exception as e:
            error_msg = f"\\textbf{{Error al calcular la inversa:}} {str(e)}"
            doc.append(NoEscape(error_msg))
    
    # Sección 4: Conclusión
    with doc.create(Section('Conclusión')):
        doc.append("Este proyecto demuestra la integración de Python con LaTeX para la generación automática de reportes matemáticos.")
        doc.append("PyLaTeX permite crear documentos profesionales con fórmulas y matrices de manera programática.")
    
    # Generar archivos
    print("📄 Generando archivos...")
    
    tex_filename = 'reporte_matrices'
    
    # Siempre generar el .tex primero
    doc.generate_tex(tex_filename)
    print(f"✅ Archivo .tex generado: {tex_filename}.tex")
    
    # Intentar compilar con pdflatex directamente
    print("🔄 Intentando compilar con pdflatex...")
    if compilar_con_pdflatex(f"{tex_filename}.tex"):
        print("🎉 ¡PDF generado exitosamente!")
    else:
        print("💡 Usa Overleaf.com para compilar el archivo .tex online")
        print("📖 Instrucciones para Overleaf:")
        print("   1. Ve a https://www.overleaf.com")
        print("   2. Crea un nuevo proyecto")
        print("   3. Copia y pega el contenido de reporte_matrices.tex")
        print("   4. Presiona 'Recompilar'")

if __name__ == "__main__":
    generar_reporte_completo()
    print("\n" + "="*50)
    print("📁 ARCHIVOS GENERADOS:")
    print("   - reporte_matrices.tex (listo para compilar)")
    print("   - reporte_matrices.pdf (si la compilación fue exitosa)")
    print("="*50)