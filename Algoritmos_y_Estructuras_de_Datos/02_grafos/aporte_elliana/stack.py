# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/stack (1).py
# Guía, comparación y reparaciones: ver README.md de esta carpeta y ../../00_documentacion/APORTE_ELLIANA.md.
# EXPLICACIÓN EN ESPAÑOL
# Implementa una pila LIFO: sale primero el último elemento agregado.
# Origen: stack (1).py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga copy, deepcopy desde copy para reutilizar sus operaciones.
from copy import copy, deepcopy
# Carga Any desde typing para reutilizar sus operaciones.
from typing import Any


# Pila LIFO almacenada en una lista privada; el extremo final es la cima.
class Stack:

    # Inicializa los atributos que usará cada nueva instancia de Stack.
    def __init__(self):
        # Inicializa self.__elements como lista vacía para acumular elementos.
        # Crea el almacenamiento interno; la estructura comienza sin elementos.
        self.__elements = []

    # Agrega un elemento a la cima de la pila.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def push(self, value: Any) -> None:
        # Agrega value al final de self.__elements.
        self.__elements.append(value)

    # Retira y devuelve el elemento de la cima de la pila.
    def pop(self) -> Any:
        # Entrega a quien llamó la función el elemento retirado de self.__elements desde la posición
        # indicada o, sin índice, desde el final.
        return self.__elements.pop()

    # Muestra la pila desde una copia para no consumir la original.
    def show(self) -> None:
        # Guarda en stack_aux una pila LIFO vacía para guardar los resultados.
        stack_aux = Stack()
        # Actualiza la lista privada de elementos con el resultado de copy con los argumentos indicados.
        stack_aux.__elements = copy(self.__elements)

        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla stack_aux.size() > 0.
        while stack_aux.size() > 0:
            # Guarda en value el elemento retirado de stack_aux desde la posición indicada o, sin
            # índice, desde el final.
            value = stack_aux.pop()
            print(value)

        # stack_aux = Stack()

        # while self.size() > 0:
        #     value = self.pop()
        #     print(value)
        #     stack_aux.push(value)

        # while stack_aux.size() > 0:
        #     value = stack_aux.pop()
        #     self.push(value)

    # Devuelve la cantidad de elementos almacenados.
    def size(self) -> int:
        # Entrega a quien llamó la función la cantidad de elementos de self.__elements.
        return len(self.__elements)

    # Consulta el último elemento sin sacarlo; sin elementos devuelve None.
    def on_top(self) -> Any:
        # Ejecuta esta rama cuando se cumple: self.size() > 0.
        if self.size() > 0:
            # Entrega a quien llamó la función el dato de self.__elements ubicado en la posición o clave
            # -1.
            return self.__elements[-1]
