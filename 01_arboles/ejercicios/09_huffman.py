# EJERCICIO
# Crear códigos de Huffman
#
# PARA QUÉ SIRVE
# Asignar una secuencia de ceros y unos a cada letra de un texto, procurando usar menos bits para
# las letras más frecuentes.
#
# DATOS QUE USA
# Se usa la frase escrita dentro de main. También cuentan los espacios y los signos.
#
# IDEA PARA ENTENDERLO
# Primero se cuenta cada carácter. Después se unen repetidamente los dos grupos menos frecuentes
# hasta formar un árbol.
#
# QUÉ VAS A VER
# La salida es una tabla de carácter y código. El programa no guarda un archivo comprimido ni
# incluye la función que lo descomprime.
#
# EJEMPLO PARA SEGUIRLO
# Al bajar por una rama izquierda se agrega 0; al bajar por una derecha se agrega 1. El camino
# completo hasta una letra es su código.
#

# NOMBRES QUE APARECEN EN EL CÓDIGO
# root: nodo desde el que estamos trabajando; left: su hijo izquierdo; right: su hijo derecho.
# value: el valor usado para ordenar; other_value u other_values: su ficha con más información.
# Cuando una función se llama a sí misma con un hijo, repite la misma tarea en esa rama menor.
#

# PREPARACIÓN. Estas líneas permiten encontrar las clases auxiliares de este tema. No resuelven el
# ejercicio; el trabajo con los datos empieza después de los imports.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

import heapq
from collections import Counter

class HuffmanNode:
    # Crea un nodo con su carácter y cantidad de apariciones. Sus dos hijos empiezan vacíos.
    def __init__(self, char: str, freq: int):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Permite comparar dos nodos cuando heapq elige el menor. Compara frecuencias y usa el carácter
    # como desempate cuando puede.
    def __lt__(self, other):
        if self.freq == other.freq:
            if self.char is not None and other.char is not None:
                return self.char < other.char
            return self.char is not None
        return self.freq < other.freq

class HuffmanTree:
    # Empieza con un árbol sin nodos. construir_arbol lo llenará cuando reciba las frecuencias.
    def __init__(self):
        self.root = None

    # Recibe las cantidades por carácter y guarda el árbol completo en self.root. Requiere que haya
    # al menos un carácter.
    def construir_arbol(self, frecuencias: dict):
        # PASO 1. Creamos un nodo por carácter, acompañado de cuántas veces aparece. heapq permite
        # sacar primero el que tiene menor frecuencia.
        heap = [HuffmanNode(char, freq) for char, freq in frecuencias.items()]
        heapq.heapify(heap)

        # PASO 2. Mientras haya más de un árbol, sacamos los dos menos frecuentes y los unimos. Así
        # las letras frecuentes tienden a quedar con caminos más cortos.
        while len(heap) > 1:
            izquierda = heapq.heappop(heap)
            derecha = heapq.heappop(heap)

            # El padre representa al grupo completo: su frecuencia es la suma de los dos grupos que
            # une. No representa una letra, por eso usa None.
            nodo_padre = HuffmanNode(None, izquierda.freq + derecha.freq)
            nodo_padre.left = izquierda
            nodo_padre.right = derecha

            heapq.heappush(heap, nodo_padre)

        # Al terminar queda un solo árbol. OJO: si no había caracteres, la lista estaría vacía y
        # esta línea fallaría.
        self.root = heap[0]

    # Devuelve un diccionario: cada clave es un carácter y cada valor es su camino de ceros y unos.
    def generar_codigos(self):
        codigos = {}
        self._generar_codigos_recursivo(self.root, "", codigos)
        return codigos

    # Recibe el nodo actual, el camino acumulado y el diccionario de resultados. Avanza por las
    # ramas hasta encontrar letras y guardar sus códigos.
    def _generar_codigos_recursivo(self, nodo, codigo_actual, codigos):
        if nodo is not None:
            if nodo.char is not None:
                # Llegamos a una letra: el camino de ceros y unos acumulado es el código que le
                # corresponde. Con una sola letra distinta, esta versión produciría un código vacío.
                codigos[nodo.char] = codigo_actual
            # PASO 3. Bajamos por las ramas: agregamos 0 al tomar la izquierda y 1 al tomar la
            # derecha. Cada llamada sigue desde el camino que recibió.
            self._generar_codigos_recursivo(nodo.left, codigo_actual + "0", codigos)
            self._generar_codigos_recursivo(nodo.right, codigo_actual + "1", codigos)

# Recibe un texto y devuelve cuántas veces aparece cada carácter. Por ejemplo, aba tiene dos a y una
# b.
def calcular_frecuencias(texto: str) -> dict:
    # Por ejemplo, Counter("aba") produce dos apariciones de a y una de b.
    return Counter(texto)

# Ejecuta el ejemplo de Huffman: elige un texto, cuenta sus caracteres, construye el árbol y muestra
# la tabla de códigos.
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
