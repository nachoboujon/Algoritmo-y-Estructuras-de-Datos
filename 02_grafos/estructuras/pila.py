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

class Stack:

    # Crea una pila vacía. La última posición de su lista será la parte de arriba.
    def __init__(self):
        self.__elements = []

    # Recibe un dato y lo agrega arriba de la pila. Será el próximo que se retire.
    def push(self, element):
        self.__elements.append(element)

    # Retira el dato de arriba, es decir, el último que entró. Conviene comprobar antes que la pila
    # tenga elementos.
    def pop(self):
        if len(self.__elements) > 0:
            return self.__elements.pop()
        else:
            return None

    # Mira el dato de arriba sin quitarlo. Devuelve None si no hay ninguno.
    def on_top(self):
        if len(self.__elements) > 0:
            return self.__elements[-1]
        else:
            return None

    # Devuelve cuántos datos hay en la pila.
    def size(self):
        return len(self.__elements)

    # Devuelve True si ya no hay datos para retirar y False si todavía queda alguno.
    def is_empty(self):
        return len(self.__elements) == 0

    # Permite acceder a todos los datos guardados. Devuelve la lista interna: modificarla desde
    # afuera también modifica la pila.
    def get_elements(self):
        return self.__elements
