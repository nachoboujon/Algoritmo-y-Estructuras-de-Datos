# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Heap máximo especializado en pedidos.
# Origen: codigo/heap/HeapMax.py
#
# Objetivo: Define Pedido y una cola de prioridad que compara solo el campo de prioridad; evita
# comparar objetos Pedido cuando hay empates.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

# Registro con el general solicitante, el planeta y la descripción de la solicitud.
class Pedido:
    # Guarda general, planeta y descripción del pedido para que las reglas puedan asignarle una
    # prioridad.
    def __init__(self, general: str, planeta: str, descripcion: str):
        self.general = general
        self.planeta = planeta
        self.descripcion = descripcion

    # Devuelve una cadena legible con general, planeta y descripción para mostrar un Pedido en
    # pantalla.
    def __repr__(self):
        return f"Pedido(general='{self.general}', planeta='{self.planeta}', descripcion='{self.descripcion}')"

# Montículo máximo: la raíz contiene el mayor valor o prioridad; no se ordena por completo toda la
# lista.
class HeapMax:
    # Crea una lista interna vacía para almacenar los elementos de la estructura.
    def __init__(self):
        self.elements = []

    # Agrega value al final de la lista y lo hace flotar para restablecer la propiedad del heap.
    def add(self, value):
        self.elements.append(value)
        self.float(len(self.elements) - 1)

    # Extrae y devuelve la raíz; coloca el último elemento en su lugar y lo hunde. Si está vacío,
    # devuelve None.
    def remove(self):
        if len(self.elements) > 0:
            self.interchange(0, len(self.elements) - 1)
            value = self.elements.pop()
            self.sink(0)
            return value
        else:
            return None

    # Intercambia las posiciones index_1 e index_2 de la lista interna; no devuelve valor.
    def interchange(self, index_1, index_2):
        self.elements[index_1], self.elements[index_2] = self.elements[index_2], self.elements[index_1]

    # Hace subir el elemento mientras mejora la prioridad de su padre, ubicado en (index - 1) // 2.
    def float(self, index):
        # En la representación por lista, el padre de i se ubica en (i-1)//2.
        father = (index - 1) // 2
        while index > 0 and self.elements[index][0] > self.elements[father][0]:  # Comparar prioridades
            self.interchange(index, father)
            index = father
            # En la representación por lista, el padre de i se ubica en (i-1)//2.
            father = (index - 1) // 2

    # Compara el nodo con sus hijos 2*index+1 y 2*index+2; lo baja por el hijo de mayor prioridad
    # hasta recuperar el orden.
    def sink(self, index):
        # Los hijos de i se ubican en 2*i+1 y 2*i+2; se verifican los límites para no salir de la
        # lista.
        left_child = (index * 2) + 1
        control = True
        while control and left_child < len(self.elements):
            right_child = (index * 2) + 2
            max = left_child
            if right_child < len(self.elements):
                if self.elements[right_child][0] > self.elements[left_child][0]:  # Comparar prioridades
                    max = right_child
            if self.elements[index][0] < self.elements[max][0]:  # Comparar prioridades
                self.interchange(index, max)
                index = max
                # Los hijos de i se ubican en 2*i+1 y 2*i+2; se verifican los límites para no salir
                # de la lista.
                left_child = (index * 2) + 1
            else:
                control = False

    # Inserta value con priority. En HeapMax gana el número mayor; en HeapMin, el menor.
    def arrive(self, value, priority):
        self.add((priority, value))  # Almacenar como tupla (prioridad, Pedido)

    # Extrae y devuelve la entrada de mayor prioridad mediante remove. Se conserva el nombre
    # original escrito con una sola t.
    def atention(self):
        return self.remove()
