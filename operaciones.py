import numpy as np
from latex_utils import matriz_a_latex, paso_gauss_latex

def determinante_gauss(matriz, mostrar_pasos=True):
    """
    Calcula el determinante usando eliminación gaussiana
    Retorna el determinante y los pasos en LaTeX
    """
    if matriz.shape[0] != matriz.shape[1]:
        raise ValueError("La matriz debe ser cuadrada")
    
    A = matriz.astype(float).copy()
    n = A.shape[0]
    pasos_latex = []
    det = 1.0
    cambios_signo = 0
    
    if mostrar_pasos:
        pasos_latex.append(f"\\textbf{{Matriz original:}}\n\n${matriz_a_latex(A)}$\n\n")
    
    for i in range(n):
        # Pivoteo parcial
        max_row = i + np.argmax(np.abs(A[i:, i]))
        if max_row != i:
            A[[i, max_row]] = A[[max_row, i]]
            cambios_signo += 1
            if mostrar_pasos:
                pasos_latex.append(f"\\textbf{{Intercambio de filas {i+1} y {max_row+1}:}}\n\n${matriz_a_latex(A)}$\n\n")
        
        if abs(A[i, i]) < 1e-10:  # Usar tolerancia para ceros
            return 0, pasos_latex
        
        det *= A[i, i]
        
        # Eliminación
        for j in range(i + 1, n):
            factor = A[j, i] / A[i, i]
            A[j, i:] -= factor * A[i, i:]
            
            if mostrar_pasos and abs(factor) > 1e-10:
                pasos_latex.append(f"\\textbf{{F{j+1} = F{j+1} - ({factor:.2f})×F{i+1}:}}\n\n${matriz_a_latex(A)}$\n\n")
    
    det *= (-1) ** cambios_signo
    
    if mostrar_pasos:
        pasos_latex.append(f"\\textbf{{Determinante:}} {det:.2f}")
    
    return det, pasos_latex

def matriz_inversa_pasos(matriz):
    """
    Calcula la matriz inversa mostrando pasos
    Retorna la inversa y los pasos en LaTeX
    """
    if matriz.shape[0] != matriz.shape[1]:
        raise ValueError("La matriz debe ser cuadrada")
    
    n = matriz.shape[0]
    A = matriz.astype(float)
    identidad = np.eye(n)
    
    # Matriz aumentada
    aumentada = np.hstack([A, identidad])
    pasos_latex = []
    
    pasos_latex.append(f"\\textbf{{Matriz original:}}\n\n${matriz_a_latex(A)}$\n\n")
    pasos_latex.append(f"\\textbf{{Matriz aumentada [A|I]:}}\n\n${matriz_a_latex(aumentada)}$\n\n")
    
    # Eliminación hacia adelante
    for i in range(n):
        # Pivoteo
        max_row = i + np.argmax(np.abs(aumentada[i:, i]))
        if max_row != i:
            aumentada[[i, max_row]] = aumentada[[max_row, i]]
            pasos_latex.append(f"\\textbf{{Intercambio F{i+1} con F{max_row+1}:}}\n\n${matriz_a_latex(aumentada)}$\n\n")
        
        # Hacer pivote 1
        pivote = aumentada[i, i]
        aumentada[i] = aumentada[i] / pivote
        pasos_latex.append(f"\\textbf{{F{i+1} = F{i+1} / {pivote:.2f}:}}\n\n${matriz_a_latex(aumentada)}$\n\n")
        
        # Eliminación
        for j in range(n):
            if j != i:
                factor = aumentada[j, i]
                aumentada[j] -= factor * aumentada[i]
                if abs(factor) > 1e-10:
                    pasos_latex.append(f"\\textbf{{F{j+1} = F{j+1} - ({factor:.2f})×F{i+1}:}}\n\n${matriz_a_latex(aumentada)}$\n\n")
    
    inversa = aumentada[:, n:]
    pasos_latex.append(f"\\textbf{{Matriz inversa:}}\n\n${matriz_a_latex(inversa)}$\n\n")
    
    return inversa, pasos_latex