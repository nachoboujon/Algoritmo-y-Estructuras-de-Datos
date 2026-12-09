# ESTRUCTURA AUXILIAR
# Pila: recuperar primero lo último guardado
#
# PARA QUÉ SIRVE
# Funciona como una pila de platos: se agrega arriba y se retira primero lo de arriba. Ejemplo:
# guardamos A y B; al sacar, sale B antes que A.
#
# CÓMO LEERLA
# push guarda, pop retira y on_top sólo mira el último. Los caminos calculados por el grafo se
# guardan aquí para recuperarlos después.
#

from copy import copy, deepcopy
from typing import Any

class Stack:

    # Crea una pila vacía. La última posición de su lista será la parte de arriba.
    def __init__(self):
        self.__elements = []

    # Recibe un dato y lo agrega arriba de la pila. Será el próximo que se retire.
    def push(self, value: Any) -> None:
        self.__elements.append(value)

    # Retira el dato de arriba, es decir, el último que entró. Conviene comprobar antes que la pila
    # tenga elementos.
    def pop(self) -> Any:
        return self.__elements.pop()

    # Muestra la pila de arriba hacia abajo usando una copia, para que el contenido original no se
    # pierda.
    def show(self) -> None:
        stack_aux = Stack()
        stack_aux.__elements = copy(self.__elements)

        while stack_aux.size() > 0:
            value = stack_aux.pop()
            print(value)

    # Devuelve cuántos datos hay en la pila.
    def size(self) -> int:
        return len(self.__elements)

    # Mira el dato de arriba sin quitarlo. Devuelve None si no hay ninguno.
    def on_top(self) -> Any:
        if self.size() > 0:
            return self.__elements[-1]
