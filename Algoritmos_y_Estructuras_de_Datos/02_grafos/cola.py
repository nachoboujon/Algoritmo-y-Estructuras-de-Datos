# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Cola FIFO auxiliar de grafos.
# Origen: codigo/grafo/cola.py
#
# Objetivo: Se usa para guardar los vértices pendientes en el recorrido en amplitud.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.



# Cola FIFO: el primer elemento que entra es el primero que sale.
class Queue:

    # Crea una lista interna vacía para almacenar los elementos de la estructura.
    def __init__(self):
        self.__elements = []

    # Encola element al final para mantener el orden FIFO.
    def arrive(self, element):
        self.__elements.append(element)

    # Retira y devuelve el primer elemento de la cola (FIFO), o None si está vacía. pop(0) desplaza
    # el resto y cuesta O(n).
    def attention(self):
        if len(self.__elements) > 0:
            return self.__elements.pop(0)
        else:
            return None
    
    # Devuelve la cantidad actual de elementos de la estructura en O(1).
    def size(self):
        return len(self.__elements)

    # Consulta el primer elemento de la cola sin retirarlo; devuelve None si está vacía.
    def on_front(self):
        if len(self.__elements) > 0:
            return self.__elements[0]
        else:
            return None
    
    # Retira el frente y lo agrega al final si no es None. No permite distinguir un None guardado de
    # una cola vacía.
    def move_to_end(self):
        element = self.attention()
        if element is not None:
            self.arrive(element)
