import numpy as np
import random

def matriz_fila(filas=1, columnas=3, rango=(-10, 10)):
    """Genera una matriz fila aleatoria"""
    return np.random.randint(rango[0], rango[1], (filas, columnas))

def matriz_columna(filas=3, columnas=1, rango=(-10, 10)):
    """Genera una matriz columna aleatoria"""
    return np.random.randint(rango[0], rango[1], (filas, columnas))

def matriz_cuadrada(n=3, rango=(-10, 10)):
    """Genera una matriz cuadrada aleatoria"""
    return np.random.randint(rango[0], rango[1], (n, n))

def matriz_rectangular(filas=2, columnas=3, rango=(-10, 10)):
    """Genera una matriz rectangular aleatoria"""
    return np.random.randint(rango[0], rango[1], (filas, columnas))

def matriz_diagonal(n=3, rango=(-10, 10)):
    """Genera una matriz diagonal aleatoria"""
    diagonal = np.random.randint(rango[0], rango[1], n)
    return np.diag(diagonal)

def matriz_triangular_superior(n=3, rango=(-10, 10)):
    """Genera una matriz triangular superior aleatoria"""
    matriz = np.random.randint(rango[0], rango[1], (n, n))
    return np.triu(matriz)

def matriz_triangular_inferior(n=3, rango=(-10, 10)):
    """Genera una matriz triangular inferior aleatoria"""
    matriz = np.random.randint(rango[0], rango[1], (n, n))
    return np.tril(matriz)

def matriz_identidad(n=3):
    """Genera una matriz identidad"""
    return np.eye(n, dtype=int)

def matriz_nula(filas=3, columnas=3):
    """Genera una matriz nula"""
    return np.zeros((filas, columnas), dtype=int)