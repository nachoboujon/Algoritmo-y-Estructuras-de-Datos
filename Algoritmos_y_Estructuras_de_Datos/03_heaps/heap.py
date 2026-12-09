# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Implementaciones generales de heap máximo y mínimo.
# Origen: codigo/heap/heap.py
#
# Objetivo: Representa un árbol completo en una lista; permite insertar, extraer, ordenar y cambiar
# prioridades. La versión de grafos conserva el mismo algoritmo.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.



# Montículo máximo: la raíz contiene el mayor valor o prioridad; no se ordena por completo toda la
# lista.
class HeapMax():

    # Crea una lista interna vacía para almacenar los elementos de la estructura.
    def __init__(self):
        self.elements = []
    
    # Agrega value al final de la lista y lo hace flotar para restablecer la propiedad del heap.
    def add(self, value):
        self.elements.append(value)
        self.float(len(self.elements)-1)

    # Extrae y devuelve la raíz; coloca el último elemento en su lugar y lo hunde. Si está vacío,
    # devuelve None.
    def remove(self):
        if len(self.elements) > 0:
            self.interchange(0, len(self.elements)-1)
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
        father = (index-1) // 2
        while index > 0 and self.elements[index] > self.elements[father]:
            self.interchange(index, father)
            index = father
            # En la representación por lista, el padre de i se ubica en (i-1)//2.
            father = (index-1) // 2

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
                if self.elements[right_child] > self.elements[left_child]:
                    max = right_child
            if self.elements[index] < self.elements[max]:
                self.interchange(index, max)
                index = max
                # Los hijos de i se ubican en 2*i+1 y 2*i+2; se verifican los límites para no salir
                # de la lista.
                left_child = (index * 2) + 1
            else:
                control = False

    # Usa elements como lista interna y hace flotar sus elementos. Comparte la lista recibida; esta
    # implementación cuesta O(n log n).
    def heapify(self, elements):
        # Se conserva la misma referencia a la lista recibida: posteriores cambios del heap también
        # afectan esa lista.
        self.elements = elements
        for i in range(len(self.elements)):
            self.float(i)

    # Extrae repetidamente la raíz y devuelve una lista ordenada: descendente en HeapMax, ascendente
    # en HeapMin. Vacía el heap.
    def sort(self):
        result = []
        amount_elements = len(self.elements)
        for i in range(amount_elements):
            value = self.remove()
            result.append(value)
        return result
    
    # Busca linealmente una entrada cuyo dato[0] coincida con value; devuelve su índice o None.
    # Requiere ese formato de datos.
    def search(self, value):
        for index, element in enumerate(self.elements):
            # Esta búsqueda supone entradas [prioridad, dato] donde dato[0] identifica al elemento;
            # no sirve para cualquier dato escalar.
            if element[1][0] == value:
                return index
    
    # Inserta value con priority. En HeapMax gana el número mayor; en HeapMin, el menor.
    def arrive(self, value, priority):
        self.add([priority, value])

    # Extrae y devuelve la entrada de mayor prioridad mediante remove. Se conserva el nombre
    # original escrito con una sola t.
    def atention(self):
        return self.remove()

    # Cambia la prioridad de una entrada [prioridad, dato] y la hace flotar o hundir. Se conserva el
    # nombre original; presupone un índice válido.
    def change_proirity(self, index, new_priority):
        if index < len(self.elements):
            previous_priority = self.elements[index][0]
            self.elements[index][0] = new_priority
            if new_priority > previous_priority:
                self.float(index)
            elif new_priority < previous_priority:
                self.sink(index)


# Montículo mínimo: la raíz contiene el menor valor o prioridad; se usa para atender primero el
# costo menor.
class HeapMin():

    # Crea una lista interna vacía para almacenar los elementos de la estructura.
    def __init__(self):
        self.elements = []
    
    # Agrega value al final de la lista y lo hace flotar para restablecer la propiedad del heap.
    def add(self, value):
        self.elements.append(value)
        self.float(len(self.elements)-1)

    # Extrae y devuelve la raíz; coloca el último elemento en su lugar y lo hunde. Si está vacío,
    # devuelve None.
    def remove(self):
        if len(self.elements) > 0:
            self.interchange(0, len(self.elements)-1)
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
        father = (index-1) // 2
        while index > 0 and self.elements[index] < self.elements[father]:
            self.interchange(index, father)
            index = father
            # En la representación por lista, el padre de i se ubica en (i-1)//2.
            father = (index-1) // 2

    # Compara el nodo con sus hijos 2*index+1 y 2*index+2; lo baja por el hijo de mayor prioridad
    # hasta recuperar el orden.
    def sink(self, index):
        # Los hijos de i se ubican en 2*i+1 y 2*i+2; se verifican los límites para no salir de la
        # lista.
        left_child = (index * 2) + 1
        control = True
        while control and left_child < len(self.elements):
            right_child = (index * 2) + 2
            min = left_child
            if right_child < len(self.elements):
                if self.elements[right_child] < self.elements[left_child]:
                    min = right_child
            if self.elements[index] > self.elements[min]:
                self.interchange(index, min)
                index = min
                # Los hijos de i se ubican en 2*i+1 y 2*i+2; se verifican los límites para no salir
                # de la lista.
                left_child = (index * 2) + 1
            else:
                control = False

    # Usa elements como lista interna y hace flotar sus elementos. Comparte la lista recibida; esta
    # implementación cuesta O(n log n).
    def heapify(self, elements):
        # Se conserva la misma referencia a la lista recibida: posteriores cambios del heap también
        # afectan esa lista.
        self.elements = elements
        for i in range(len(self.elements)):
            self.float(i)

    # Extrae repetidamente la raíz y devuelve una lista ordenada: descendente en HeapMax, ascendente
    # en HeapMin. Vacía el heap.
    def sort(self):
        result = []
        amount_elements = len(self.elements)
        for i in range(amount_elements):
            value = self.remove()
            result.append(value)
        return result

    # Busca linealmente una entrada cuyo dato[0] coincida con value; devuelve su índice o None.
    # Requiere ese formato de datos.
    def search(self, value):
        for index, element in enumerate(self.elements):
            # Esta búsqueda supone entradas [prioridad, dato] donde dato[0] identifica al elemento;
            # no sirve para cualquier dato escalar.
            if element[1][0] == value:
                return index

    # Inserta value con priority. En HeapMax gana el número mayor; en HeapMin, el menor.
    def arrive(self, value, priority):
        self.add([priority, value])

    # Extrae y devuelve la entrada de mayor prioridad mediante remove. Se conserva el nombre
    # original escrito con una sola t.
    def atention(self):
        return self.remove()

    # Cambia la prioridad de una entrada [prioridad, dato] y la hace flotar o hundir. Se conserva el
    # nombre original; presupone un índice válido.
    def change_proirity(self, index, new_priority):
        if index < len(self.elements):
            previous_priority = self.elements[index][0]
            self.elements[index][0] = new_priority
            if new_priority < previous_priority:
                self.float(index)
            elif new_priority > previous_priority:
                self.sink(index)


# h = HeapMin()
# h.add(17)
# h.add(3)
# h.add(20)
# h.add(1)
# h.add(15)
# h.add(30)
# print(h.elements)
# a = input()
# elements = [19, 50, 10, 0, 40, 25]
# h.heapify(elements)
# print(h.elements)
# a =input()
# print(h.sort())

# nombres = ['ana', 'juan', 'mario', 'julieta', 'pepito', 'lola']
# from random import randint

# for nombre in nombres:
#     priority = randint(1,3)
#     h.arrive(nombre, priority)

#     print(h.elements)
#     a = input()

# while len(h.elements) > 0:
#     print(h.atention())

# h.elements = [[1, 'pepito'], [1, 'mario'], [1, 'ana'], [2, 'juan'], [2, 'julieta'], [3, 'lola']]

# h.change_proirity(0, 3)

# print(h.elements)
# a = input()
# while len(h.elements) > 0:
#     print(h.atention())
