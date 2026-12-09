# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Construcción de un árbol de Huffman.
# Origen: codigo/arbol/arbol_24.py
#
# Objetivo: Cuenta caracteres, une las dos frecuencias mínimas mediante heapq y genera códigos
# binarios. Muestra códigos; no implementa compresión de archivos ni decodificación.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

import heapq
from collections import Counter

# Nodo de Huffman: char identifica la hoja, freq mide su frecuencia y left/right guardan los hijos.
class HuffmanNode:
    # Guarda el carácter y su frecuencia; comienza sin hijos. char=None se usa para nodos internos.
    def __init__(self, char: str, freq: int):
        self.char = char  # Carácter
        self.freq = freq  # Frecuencia del carácter
        self.left = None  # Hijo izquierdo
        self.right = None  # Hijo derecho

    # Permite usar nodos en heapq: compara frecuencias y, ante empate, los caracteres cuando están
    # disponibles.
    def __lt__(self, other):
        # Comparar nodos por frecuencia, y por carácter en caso de empate
        if self.freq == other.freq:
            if self.char is not None and other.char is not None:
                return self.char < other.char
            return self.char is not None  # True si self tiene carácter, False si no
        return self.freq < other.freq

# Construye y recorre el árbol de códigos prefijos; los símbolos son hojas y los nodos internos
# suman frecuencias.
class HuffmanTree:
    # Inicializa root=None hasta construir el árbol a partir de las frecuencias.
    def __init__(self):
        self.root = None  # Raíz del árbol

    # Recibe un diccionario de frecuencias no vacío; une los dos nodos menos frecuentes hasta
    # guardar la raíz del árbol.
    def construir_arbol(self, frecuencias: dict):
        # Crear una lista de nodos de Huffman
        heap = [HuffmanNode(char, freq) for char, freq in frecuencias.items()]
        # heapq mantiene en la raíz el nodo de frecuencia mínima para combinar siempre los dos menos
        # frecuentes.
        heapq.heapify(heap)

        # Cada unión reduce en uno la cantidad de árboles y suma las frecuencias de sus raíces.
        while len(heap) > 1:
            izquierda = heapq.heappop(heap)
            derecha = heapq.heappop(heap)

            nodo_padre = HuffmanNode(None, izquierda.freq + derecha.freq)
            nodo_padre.left = izquierda
            nodo_padre.right = derecha

            heapq.heappush(heap, nodo_padre)

        # CASO LÍMITE: si el texto es vacío no hay posición 0; el código original necesita ese
        # control.
        self.root = heap[0]  # La raíz del árbol es el único nodo restante

    # Devuelve un diccionario carácter -> cadena de bits, recorriendo el árbol desde la raíz.
    def generar_codigos(self):
        codigos = {}
        self._generar_codigos_recursivo(self.root, "", codigos)
        return codigos

    # Acumula 0 al ir a la izquierda y 1 a la derecha; al llegar a una hoja guarda su código en
    # codigos.
    def _generar_codigos_recursivo(self, nodo, codigo_actual, codigos):
        if nodo is not None:
            if nodo.char is not None:  # Es un nodo hoja
                # Con un único símbolo distinto el código queda vacío; hace falta acordar un código
                # como 0 para ese caso especial.
                codigos[nodo.char] = codigo_actual
            self._generar_codigos_recursivo(nodo.left, codigo_actual + "0", codigos)
            self._generar_codigos_recursivo(nodo.right, codigo_actual + "1", codigos)

# Devuelve Counter(texto): cuántas veces aparece cada carácter, incluyendo espacios, tildes y
# signos.
def calcular_frecuencias(texto: str) -> dict:
    return Counter(texto)

# Ejecuta la demostración de Huffman: cuenta frecuencias, construye el árbol e imprime los códigos
# de cada carácter.
def main():
    texto = "este es un ejemplo de texto, para generar un árbol de Huffman."
    frecuencias = calcular_frecuencias(texto)
    print("Frecuencias de caracteres:", frecuencias)

    arbol_huffman = HuffmanTree()
    arbol_huffman.construir_arbol(frecuencias)
    codigos_huffman = arbol_huffman.generar_codigos()

    print("Códigos de Huffman:")
    for char, codigo in codigos_huffman.items():
        print(f"'{char}': {codigo}")

if __name__ == "__main__":
    main()
