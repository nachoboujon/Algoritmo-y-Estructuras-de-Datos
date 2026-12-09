# ESTRUCTURA AUXILIAR
# Heap: elegir por prioridad
#
# PARA QUÉ SIRVE
# Guarda datos de modo que el próximo a atender quede en la posición 0 de una lista. HeapMin elige
# el menor valor; HeapMax elige el mayor. No significa que toda la lista esté ordenada.
#
# CÓMO LEERLA
# El elemento de posición i tiene a su padre en (i-1)//2. Sus hijos están en 2*i+1 y 2*i+2. float
# lo sube y sink lo baja cuando cambia el orden de prioridades.
#

from typing import Any

class HeapMax():

    # Crea la lista vacía del heap. El dato prioritario ocupará la posición 0 cuando haya elementos.
    def __init__(self):
        self.elements = []

    # Recibe un dato, lo agrega al final y lo hace subir hasta el lugar que le corresponde por
    # prioridad.
    def add_element(self, value: Any) -> None:
        self.elements.append(value)
        self.float(self.size()-1)

    # Retira la raíz, que contiene el dato prioritario, y reacomoda el último elemento para preparar
    # la siguiente extracción.
    def delete_element(self) -> Any:
        self.elements[0], self.elements[-1] = self.elements[-1], self.elements[0]
        value = self.elements.pop()
        self.sink(0)
        return value

    # Devuelve cuántas entradas quedan guardadas. Se usa para saber si todavía hay algo pendiente de
    # atención.
    def size(self) -> int:
        return len(self.elements)

    # Mientras un dato deba ir antes que su padre, intercambia sus posiciones y sigue comparando más
    # arriba. Es lo que se llama hacer flotar. En esta clase, el número mayor tiene preferencia.
    def float(self, index) -> None:
        while index > 0 and self.elements[index] > self.elements[(index -1) // 2]:
            # Ubicamos al padre usando la posición de lista, no un enlace entre objetos. Después de
            # subir un nivel hay que recalcularlo.
            father = (index -1) // 2
            self.elements[index], self.elements[father] = self.elements[father], self.elements[index]
            index = father

    # Compara el dato con sus hijos y lo baja por el hijo que debe atenderse antes. Repite hasta que
    # ya esté en una posición válida. En esta clase, el número mayor tiene preferencia.
    def sink(self, index) -> None:
        left = (index * 2) + 1
        control = True
        while control and left < self.size():
            right =  (index * 2) + 2
            max = left
            if right < self.size():
                max = max if self.elements[max] > self.elements[right] else right

            if self.elements[index] < self.elements[max]:
                self.elements[index], self.elements[max] = self.elements[max], self.elements[index]
                index = max
                left = (index * 2) + 1
            else:
                control = False

    # Recibe un dato y una prioridad numérica. Los guarda juntos para decidir qué dato debe salir
    # primero.
    def arrive(self, value, priority) -> None:
        self.add_element([priority, value])

    # Devuelve la entrada que tiene mayor prioridad de atención. En HeapMin es la de menor número;
    # en HeapMax, la de mayor. Con el heap vacío devuelve None.
    def attention(self) -> Any:
        result = None
        if self.size() > 0:
            result = self.delete_element()

        return result

    # Acomoda los elementos ya guardados para que cada padre respete la prioridad respecto de sus
    # hijos.
    def convert_to_heap(self) -> None:
        for i in range(len(self.elements)):
            self.float(i)

    # Devuelve una lista sacando sucesivamente el dato prioritario. OJO: no conserva los elementos
    # dentro del heap; los consume.
    def heap_sort(self) -> None:
        result = []
        while self.size() > 0:
            value = self.delete_element()
            result.append(value)

        return result

class HeapMin():

    # Crea la lista vacía del heap. El dato prioritario ocupará la posición 0 cuando haya elementos.
    def __init__(self):
        self.elements = []

    # Recibe un dato, lo agrega al final y lo hace subir hasta el lugar que le corresponde por
    # prioridad.
    def add_element(self, value: Any) -> None:
        self.elements.append(value)
        self.float(self.size()-1)

    # Retira la raíz, que contiene el dato prioritario, y reacomoda el último elemento para preparar
    # la siguiente extracción.
    def delete_element(self) -> Any:
        self.elements[0], self.elements[-1] = self.elements[-1], self.elements[0]
        value = self.elements.pop()
        self.sink(0)
        return value

    # Devuelve cuántas entradas quedan guardadas. Se usa para saber si todavía hay algo pendiente de
    # atención.
    def size(self) -> int:
        return len(self.elements)

    # Mientras un dato deba ir antes que su padre, intercambia sus posiciones y sigue comparando más
    # arriba. Es lo que se llama hacer flotar. En esta clase, el número menor tiene preferencia.
    def float(self, index) -> None:
        while index > 0 and self.elements[index] < self.elements[(index -1) // 2]:
            father = (index -1) // 2
            self.elements[index], self.elements[father] = self.elements[father], self.elements[index]
            index = father

    # Compara el dato con sus hijos y lo baja por el hijo que debe atenderse antes. Repite hasta que
    # ya esté en una posición válida. En esta clase, el número menor tiene preferencia.
    def sink(self, index) -> None:
        left = (index * 2) + 1
        control = True
        while control and left < self.size():
            right =  (index * 2) + 2
            min = left
            if right < self.size():
                min = min if self.elements[min] < self.elements[right] else right

            if self.elements[index] > self.elements[min]:
                self.elements[index], self.elements[min] = self.elements[min], self.elements[index]
                index = min
                left = (index * 2) + 1
            else:
                control = False

    # Recibe un dato y una prioridad numérica. Los guarda juntos para decidir qué dato debe salir
    # primero.
    def arrive(self, value, priority) -> None:
        self.add_element([priority, value])

    # Busca el nombre de un punto dentro de las entradas del heap y devuelve su posición. Espera que
    # el dato asociado tenga el nombre en su primera posición; no sirve para cualquier formato.
    def search(self, value):
        for index, element in enumerate(self.elements):
            if element[1][0] == value:
                return index

    # Devuelve la entrada que tiene mayor prioridad de atención. En HeapMin es la de menor número;
    # en HeapMax, la de mayor. Con el heap vacío devuelve None.
    def attention(self) -> Any:
        result = None
        if self.size() > 0:
            result = self.delete_element()

        return result

    # Acomoda los elementos ya guardados para que cada padre respete la prioridad respecto de sus
    # hijos.
    def convert_to_heap(self) -> None:
        for i in range(len(self.elements)):
            self.float(i)

    # Devuelve una lista sacando sucesivamente el dato prioritario. OJO: no conserva los elementos
    # dentro del heap; los consume.
    def heap_sort(self) -> None:
        result = []
        while self.size() > 0:
            value = self.delete_element()
            result.append(value)

        return result

    # Cambia la prioridad del dato en la posición indicada. Compara el número nuevo con el anterior
    # para saber si debe subir o bajar.
    def change_priority(self, index, new_priority):
        if index < len(self.elements):
            # Conservamos el número anterior para decidir hacia dónde mover el dato. Si se
            # reemplazara antes de comparar, no se detectaría el cambio.
            previous_priority = self.elements[index][0]
            self.elements[index][0] = new_priority
            if new_priority > previous_priority:
                self.sink(index)
            elif new_priority < previous_priority:
                self.float(index)
