# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Cantidad de nodos y completitud de un nivel.
# Origen: codigo/arbol/arbol_10.py
#
# Objetivo: Cuenta nodos a una profundidad dada y los compara con 2 ** nivel. La raíz se considera
# nivel 0; se supone un nivel entero no negativo.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from arbol_binario import BinaryTree

tree = BinaryTree()

# Devuelve cuántos nodos hay en nivel; comienza en profundidad 0 y suma ambas ramas de forma
# recursiva.
def contar_nodos_en_nivel(arbol, nivel):
    # Devuelve 0 para un nodo vacío, 1 si alcanzó el nivel buscado o la suma de los resultados de
    # ambos hijos.
    def __contar_nodos(root, nivel_actual, nivel_buscado):
        if root is None:
            return 0
        if nivel_actual == nivel_buscado:
            return 1
        else:
            return __contar_nodos(root.left, nivel_actual + 1, nivel_buscado) + \
                   __contar_nodos(root.right, nivel_actual + 1, nivel_buscado)

    return __contar_nodos(arbol.root, 0, nivel)

# Devuelve (nivel_completo, nodos_faltantes), comparando el conteo real con el máximo teórico 2 **
# nivel.
def analizar_nivel(arbol, nivel):
    nodos_en_nivel = contar_nodos_en_nivel(arbol, nivel)
    nodos_necesarios = 2 ** nivel

    nivel_completo = nodos_en_nivel == nodos_necesarios
    nodos_faltantes = nodos_necesarios - nodos_en_nivel

    return nivel_completo, nodos_faltantes

# Ejemplo de uso
arbol = BinaryTree()
arbol.insert_node(10)
arbol.insert_node(5)
arbol.insert_node(15)
arbol.insert_node(3)
arbol.insert_node(7)
arbol.insert_node(12)
arbol.insert_node(18)

nivel_a_consultar = 6
nodos_en_nivel = contar_nodos_en_nivel(arbol, nivel_a_consultar)
nivel_completo, nodos_faltantes = analizar_nivel(arbol, nivel_a_consultar)

print(f"Nodos en el nivel {nivel_a_consultar}: {nodos_en_nivel}")
print(f"¿El nivel {nivel_a_consultar} está completo? {'Sí' if nivel_completo else 'No'}")
print(f"Nodos faltantes para completar el nivel {nivel_a_consultar}: {nodos_faltantes}")
