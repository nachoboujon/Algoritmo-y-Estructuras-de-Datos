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

class HeapMax():

    # Crea la lista vacía del heap. El dato prioritario ocupará la posición 0 cuando haya elementos.
    def __init__(self):
        self.elements = []

    # Recibe un dato, lo agrega al final y lo hace subir si debe atenderse antes que su padre. Así
    # recupera el orden de prioridades.
    def add(self, value):
        self.elements.append(value)
        self.float(len(self.elements)-1)

    # Retira y devuelve el elemento que debe salir primero. Para no dejar un hueco, pone el último
    # en la raíz y lo baja hasta reacomodar el heap.
    def remove(self):
        if len(self.elements) > 0:
            self.interchange(0, len(self.elements)-1)
            value = self.elements.pop()
            self.sink(0)
            return value
        else:
            return None

    # Recibe dos posiciones e intercambia sus contenidos. Se usa para subir o bajar un dato sin
    # perderlo.
    def interchange(self, index_1, index_2):
        self.elements[index_1], self.elements[index_2] = self.elements[index_2], self.elements[index_1]

    # Mientras un dato deba ir antes que su padre, intercambia sus posiciones y sigue comparando más
    # arriba. Es lo que se llama hacer flotar. En esta clase, el número mayor tiene preferencia.
    def float(self, index):
        # Ubicamos al padre usando la posición de lista, no un enlace entre objetos. Después de
        # subir un nivel hay que recalcularlo.
        father = (index-1) // 2
        while index > 0 and self.elements[index] > self.elements[father]:
            self.interchange(index, father)
            index = father
            father = (index-1) // 2

    # Compara el dato con sus hijos y lo baja por el hijo que debe atenderse antes. Repite hasta que
    # ya esté en una posición válida. En esta clase, el número mayor tiene preferencia.
    def sink(self, index):
        # Calculamos dónde estaría el hijo izquierdo. Antes de leerlo hay que comprobar que esa
        # posición exista en la lista.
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
                left_child = (index * 2) + 1
            else:
                control = False

    # Recibe una lista y la acomoda como heap. No hace una copia: también cambia la lista que
    # recibió.
    def heapify(self, elements):
        self.elements = elements
        for i in range(len(self.elements)):
            self.float(i)

    # Saca todos los elementos por orden de prioridad y devuelve esa lista. El heap queda vacío al
    # terminar.
    def sort(self):
        result = []
        amount_elements = len(self.elements)
        for i in range(amount_elements):
            value = self.remove()
            result.append(value)
        return result

    # Busca el nombre de un punto dentro de las entradas del heap y devuelve su posición. Espera que
    # el dato asociado tenga el nombre en su primera posición; no sirve para cualquier formato.
    def search(self, value):
        for index, element in enumerate(self.elements):
            if element[1][0] == value:
                return index

    # Recibe un dato y una prioridad numérica. Los guarda juntos para decidir qué dato debe salir
    # primero.
    def arrive(self, value, priority):
        self.add([priority, value])

    # Retira y devuelve la entrada prioritaria mediante remove. La entrada contiene tanto la
    # prioridad como el dato; se conserva este nombre escrito con una sola t.
    def atention(self):
        return self.remove()

    # Recibe una posición y una prioridad nueva. Compara con la anterior y elige si el dato debe
    # subir o bajar. Se conserva el nombre original, aunque está mal escrito.
    def change_proirity(self, index, new_priority):
        if index < len(self.elements):
            # Conservamos el número anterior para decidir hacia dónde mover el dato. Si se
            # reemplazara antes de comparar, no se detectaría el cambio.
            previous_priority = self.elements[index][0]
            self.elements[index][0] = new_priority
            if new_priority > previous_priority:
                self.float(index)
            elif new_priority < previous_priority:
                self.sink(index)

class HeapMin():

    # Crea la lista vacía del heap. El dato prioritario ocupará la posición 0 cuando haya elementos.
    def __init__(self):
        self.elements = []

    # Recibe un dato, lo agrega al final y lo hace subir si debe atenderse antes que su padre. Así
    # recupera el orden de prioridades.
    def add(self, value):
        self.elements.append(value)
        self.float(len(self.elements)-1)

    # Retira y devuelve el elemento que debe salir primero. Para no dejar un hueco, pone el último
    # en la raíz y lo baja hasta reacomodar el heap.
    def remove(self):
        if len(self.elements) > 0:
            self.interchange(0, len(self.elements)-1)
            value = self.elements.pop()
            self.sink(0)
            return value
        else:
            return None

    # Recibe dos posiciones e intercambia sus contenidos. Se usa para subir o bajar un dato sin
    # perderlo.
    def interchange(self, index_1, index_2):
        self.elements[index_1], self.elements[index_2] = self.elements[index_2], self.elements[index_1]

    # Mientras un dato deba ir antes que su padre, intercambia sus posiciones y sigue comparando más
    # arriba. Es lo que se llama hacer flotar. En esta clase, el número menor tiene preferencia.
    def float(self, index):
        father = (index-1) // 2
        while index > 0 and self.elements[index] < self.elements[father]:
            self.interchange(index, father)
            index = father
            father = (index-1) // 2

    # Compara el dato con sus hijos y lo baja por el hijo que debe atenderse antes. Repite hasta que
    # ya esté en una posición válida. En esta clase, el número menor tiene preferencia.
    def sink(self, index):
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
                left_child = (index * 2) + 1
            else:
                control = False

    # Recibe una lista y la acomoda como heap. No hace una copia: también cambia la lista que
    # recibió.
    def heapify(self, elements):
        self.elements = elements
        for i in range(len(self.elements)):
            self.float(i)

    # Saca todos los elementos por orden de prioridad y devuelve esa lista. El heap queda vacío al
    # terminar.
    def sort(self):
        result = []
        amount_elements = len(self.elements)
        for i in range(amount_elements):
            value = self.remove()
            result.append(value)
        return result

    # Busca el nombre de un punto dentro de las entradas del heap y devuelve su posición. Espera que
    # el dato asociado tenga el nombre en su primera posición; no sirve para cualquier formato.
    def search(self, value):
        for index, element in enumerate(self.elements):
            if element[1][0] == value:
                return index

    # Recibe un dato y una prioridad numérica. Los guarda juntos para decidir qué dato debe salir
    # primero.
    def arrive(self, value, priority):
        self.add([priority, value])

    # Retira y devuelve la entrada prioritaria mediante remove. La entrada contiene tanto la
    # prioridad como el dato; se conserva este nombre escrito con una sola t.
    def atention(self):
        return self.remove()

    # Recibe una posición y una prioridad nueva. Compara con la anterior y elige si el dato debe
    # subir o bajar. Se conserva el nombre original, aunque está mal escrito.
    def change_proirity(self, index, new_priority):
        if index < len(self.elements):
            previous_priority = self.elements[index][0]
            self.elements[index][0] = new_priority
            if new_priority < previous_priority:
                self.float(index)
            elif new_priority > previous_priority:
                self.sink(index)
