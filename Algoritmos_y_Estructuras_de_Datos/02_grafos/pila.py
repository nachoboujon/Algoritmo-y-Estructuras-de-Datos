# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Pila LIFO auxiliar de grafos.
# Origen: codigo/grafo/pila.py
#
# Objetivo: Almacena resultados de Dijkstra y permite extraerlos en orden inverso al de inserción.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.


# Pila LIFO: el último elemento que entra es el primero que sale.
class Stack:

    # Crea una lista interna vacía para almacenar los elementos de la estructura.
    def __init__(self):
        self.__elements = []

    # Agrega element al tope de la pila (final de la lista), sin devolver valor.
    def push(self, element):
        self.__elements.append(element)

    # Retira y devuelve el último elemento agregado (LIFO), o None si la pila está vacía.
    def pop(self):
        if len(self.__elements) > 0:
            return self.__elements.pop()
        else:
            return None

    # Devuelve el elemento del tope sin retirarlo, o None si la pila está vacía.
    def on_top(self):
        if len(self.__elements) > 0:
            return self.__elements[-1]
        else:
            return None

    # Devuelve la cantidad actual de elementos de la estructura en O(1).
    def size(self):
        return len(self.__elements)

    # Devuelve True si la pila no tiene elementos y False en caso contrario.
    def is_empty(self):
        return len(self.__elements) == 0

    # Devuelve la lista interna de la pila, no una copia; modificarla también modifica la
    # estructura.
    def get_elements(self):
        return self.__elements  # Devuelve los elementos de la pila
