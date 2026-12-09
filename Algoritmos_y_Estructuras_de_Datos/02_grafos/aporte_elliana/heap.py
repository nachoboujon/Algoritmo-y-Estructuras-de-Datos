# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/heap.py
# Guía, comparación y reparaciones: ver README.md de esta carpeta y ../../00_documentacion/APORTE_ELLIANA.md.
# EXPLICACIÓN EN ESPAÑOL
# Implementa montículos mínimos y máximos y colas de prioridad.
# Origen: heap.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.


# Carga Any desde typing para reutilizar sus operaciones.
from typing import Any

# Montículo cuya raíz contiene el elemento de mayor valor o prioridad numérica.
class HeapMax():

    # Inicializa los atributos que usará cada nueva instancia de HeapMax.
    def __init__(self):
        # Inicializa self.elements como lista vacía para acumular elementos.
        # Crea el almacenamiento interno; la estructura comienza sin elementos.
        self.elements = []


    # Agrega un elemento al final del heap y lo hace subir hasta recuperar el orden.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def add_element(self, value: Any) -> None:
        # Agrega value al final de self.elements.
        self.elements.append(value)
        # flotar para restablecer orden si es necesario
        # Hace subir el elemento si su prioridad debe estar por encima de la de su padre.
        self.float(self.size()-1)

    # Intercambia raíz y último elemento, retira el prioritario y hunde la nueva raíz.
    def delete_element(self) -> Any:
        # Desempaqueta el resultado en self.elements[0], self.elements[-1], respetando ese mismo orden.
        self.elements[0], self.elements[-1] = self.elements[-1], self.elements[0]
        # Guarda en value el elemento retirado de self.elements desde la posición indicada o, sin
        # índice, desde el final.
        value = self.elements.pop()
        # hundir para reestablecer orden
        # Hace bajar el elemento si alguno de sus hijos debe quedar por encima de él.
        self.sink(0)
        # Entrega a quien llamó la función value.
        return value

    # Devuelve la cantidad de elementos almacenados.
    def size(self) -> int:
        # Entrega a quien llamó la función la cantidad de elementos de self.elements.
        return len(self.elements)

    # Compara con el padre y sube el elemento mientras tenga mayor prioridad.
    # Parámetro index: posición del elemento dentro de la lista que representa el heap.
    def float(self, index) -> None:
        # print('intentar flotar')
        # Flotación: repite los intercambios mientras el elemento deba subir y todavía tenga padre.
        while index > 0 and self.elements[index] > self.elements[(index -1) // 2]:
            # Guarda en father el índice del padre en la representación del heap.
            father = (index -1) // 2
            # print(f'flotar {index}, {father}')
            # Desempaqueta el resultado en self.elements[index], self.elements[father], respetando ese
            # mismo orden.
            self.elements[index], self.elements[father] = self.elements[father], self.elements[index]
            # Guarda en index father.
            index = father

    # Compara con los hijos y baja el elemento hasta recuperar la propiedad del heap.
    # Parámetro index: posición del elemento dentro de la lista que representa el heap.
    def sink(self, index) -> None:
        # print('intentar hundir')
        # Guarda en left la posición del hijo correspondiente dentro del heap.
        left = (index * 2) + 1
        # Guarda en control True, para activar esta condición.
        control = True
        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla control and left < self.size().
        while control and left < self.size():
            # print(self.elements)
            # input()
            # Guarda en right la posición del hijo correspondiente dentro del heap.
            right =  (index * 2) + 2
            # Guarda en max left.
            max = left
            # Ejecuta esta rama cuando se cumple: right < self.size().
            if right < self.size():
                # Guarda en max una de dos alternativas, según se cumpla self.elements[max] >
                # self.elements[right].
                max = max if self.elements[max] > self.elements[right] else right

            # Ejecuta esta rama cuando se cumple: self.elements[index] < self.elements[max].
            if self.elements[index] < self.elements[max]:
                # print(f'hundir {index}, {max}')
                # Desempaqueta el resultado en self.elements[index], self.elements[max], respetando ese
                # mismo orden.
                self.elements[index], self.elements[max] = self.elements[max], self.elements[index]
                # Guarda en index max.
                index = max
                # Guarda en left la posición del hijo correspondiente dentro del heap.
                left = (index * 2) + 1
            else:
                # Guarda en control False, para desactivar esta condición.
                control = False

    # Agrega un dato a la estructura; en el heap lo guarda junto con su prioridad.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    # Parámetro priority: prioridad numérica que determina cuándo se atiende el dato.
    def arrive(self, value, priority) -> None:
        self.add_element([priority, value])

    # Retira el siguiente dato según el orden de la estructura; devuelve None si está vacía.
    def attention(self) -> Any:
        # Guarda en result None, que indica ausencia de dato o de nodo.
        result = None
        # Ejecuta esta rama cuando se cumple: self.size() > 0.
        if self.size() > 0:
            # Guarda en result el resultado de self.delete_element con los argumentos indicados.
            result = self.delete_element()

        # Entrega a quien llamó la función result.
        return result

    # Hace flotar cada posición para reorganizar la lista con la propiedad del heap.
    def convert_to_heap(self) -> None:
        # Recorre las posiciones indicadas por range(len(self.elements)).
        # Recorre range(len(self.elements)); en cada vuelta i recibe el elemento correspondiente.
        for i in range(len(self.elements)):
            # Hace subir el elemento si su prioridad debe estar por encima de la de su padre.
            self.float(i)

    # Extrae sucesivamente los elementos prioritarios; devuelve una lista ordenada y vacía el heap.
    def heap_sort(self) -> None:
        # Inicializa result como lista vacía para acumular elementos.
        # Guarda en result una lista vacía.
        result = []
        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla self.size() > 0.
        while self.size() > 0:
            # Guarda en value el resultado de self.delete_element con los argumentos indicados.
            value = self.delete_element()
            # Agrega value al final de result.
            result.append(value)

        # Entrega a quien llamó la función result.
        return result

# Montículo cuya raíz contiene el elemento de menor valor o prioridad numérica.
class HeapMin():

    # Inicializa los atributos que usará cada nueva instancia de HeapMin.
    def __init__(self):
        # Inicializa self.elements como lista vacía para acumular elementos.
        # Crea el almacenamiento interno; la estructura comienza sin elementos.
        self.elements = []


    # Agrega un elemento al final del heap y lo hace subir hasta recuperar el orden.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def add_element(self, value: Any) -> None:
        # Agrega value al final de self.elements.
        self.elements.append(value)
        # flotar para restablecer orden si es necesario
        # Hace subir el elemento si su prioridad debe estar por encima de la de su padre.
        self.float(self.size()-1)

    # Intercambia raíz y último elemento, retira el prioritario y hunde la nueva raíz.
    def delete_element(self) -> Any:
        # Desempaqueta el resultado en self.elements[0], self.elements[-1], respetando ese mismo orden.
        self.elements[0], self.elements[-1] = self.elements[-1], self.elements[0]
        # Guarda en value el elemento retirado de self.elements desde la posición indicada o, sin
        # índice, desde el final.
        value = self.elements.pop()
        # hundir para reestablecer orden
        # Hace bajar el elemento si alguno de sus hijos debe quedar por encima de él.
        self.sink(0)
        # Entrega a quien llamó la función value.
        return value

    # Devuelve la cantidad de elementos almacenados.
    def size(self) -> int:
        # Entrega a quien llamó la función la cantidad de elementos de self.elements.
        return len(self.elements)

    # Compara con el padre y sube el elemento mientras tenga mayor prioridad.
    # Parámetro index: posición del elemento dentro de la lista que representa el heap.
    def float(self, index) -> None:
        # print('intentar flotar')
        # Flotación: repite los intercambios mientras el elemento deba subir y todavía tenga padre.
        while index > 0 and self.elements[index] < self.elements[(index -1) // 2]:
            # Guarda en father el índice del padre en la representación del heap.
            father = (index -1) // 2
            # print(f'flotar {index}, {father}')
            # Desempaqueta el resultado en self.elements[index], self.elements[father], respetando ese
            # mismo orden.
            self.elements[index], self.elements[father] = self.elements[father], self.elements[index]
            # Guarda en index father.
            index = father

    # Compara con los hijos y baja el elemento hasta recuperar la propiedad del heap.
    # Parámetro index: posición del elemento dentro de la lista que representa el heap.
    def sink(self, index) -> None:
        # print('intentar hundir')
        # Guarda en left la posición del hijo correspondiente dentro del heap.
        left = (index * 2) + 1
        # Guarda en control True, para activar esta condición.
        control = True
        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla control and left < self.size().
        while control and left < self.size():
            # print(self.elements)
            # input()
            # Guarda en right la posición del hijo correspondiente dentro del heap.
            right =  (index * 2) + 2
            # Guarda en min left.
            min = left
            # Ejecuta esta rama cuando se cumple: right < self.size().
            if right < self.size():
                # Guarda en min una de dos alternativas, según se cumpla self.elements[min] <
                # self.elements[right].
                min = min if self.elements[min] < self.elements[right] else right

            # Ejecuta esta rama cuando se cumple: self.elements[index] > self.elements[min].
            if self.elements[index] > self.elements[min]:
                # print(f'hundir {index}, {max}')
                # Desempaqueta el resultado en self.elements[index], self.elements[min], respetando ese
                # mismo orden.
                self.elements[index], self.elements[min] = self.elements[min], self.elements[index]
                # Guarda en index min.
                index = min
                # Guarda en left la posición del hijo correspondiente dentro del heap.
                left = (index * 2) + 1
            else:
                # Guarda en control False, para desactivar esta condición.
                control = False

    # Agrega un dato a la estructura; en el heap lo guarda junto con su prioridad.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    # Parámetro priority: prioridad numérica que determina cuándo se atiende el dato.
    def arrive(self, value, priority) -> None:
        self.add_element([priority, value])

    # Busca linealmente un vértice dentro de los datos del heap y devuelve su índice.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def search(self, value):
        # Recorre enumerate(self.elements); en cada vuelta guarda el elemento en (index, element).
        # Recorre enumerate(self.elements); en cada vuelta (index, element) recibe el elemento
        # correspondiente.
        for index, element in enumerate(self.elements):
            # Ejecuta esta rama cuando se cumple: element[1][0] == value.
            if element[1][0] == value:
                # Entrega a quien llamó la función index.
                return index

    # Retira el siguiente dato según el orden de la estructura; devuelve None si está vacía.
    def attention(self) -> Any:
        # Guarda en result None, que indica ausencia de dato o de nodo.
        result = None
        # Ejecuta esta rama cuando se cumple: self.size() > 0.
        if self.size() > 0:
            # Guarda en result el resultado de self.delete_element con los argumentos indicados.
            result = self.delete_element()

        # Entrega a quien llamó la función result.
        return result

    # Hace flotar cada posición para reorganizar la lista con la propiedad del heap.
    def convert_to_heap(self) -> None:
        # Recorre las posiciones indicadas por range(len(self.elements)).
        # Recorre range(len(self.elements)); en cada vuelta i recibe el elemento correspondiente.
        for i in range(len(self.elements)):
            # Hace subir el elemento si su prioridad debe estar por encima de la de su padre.
            self.float(i)

    # Extrae sucesivamente los elementos prioritarios; devuelve una lista ordenada y vacía el heap.
    def heap_sort(self) -> None:
        # Inicializa result como lista vacía para acumular elementos.
        # Guarda en result una lista vacía.
        result = []
        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla self.size() > 0.
        while self.size() > 0:
            # Guarda en value el resultado de self.delete_element con los argumentos indicados.
            value = self.delete_element()
            # Agrega value al final de result.
            result.append(value)

        # Entrega a quien llamó la función result.
        return result

    # Actualiza la prioridad y elige flotar o hundir según el cambio.
    # Parámetro index: posición del elemento dentro de la lista que representa el heap.
    # Parámetro new_priority: nueva prioridad numérica del elemento indicado.
    def change_priority(self, index, new_priority):
        # Ejecuta esta rama cuando se cumple: index < len(self.elements).
        if index < len(self.elements):
            # Guarda en previous_priority el dato de self.elements[index] ubicado en la posición o clave
            # 0.
            previous_priority = self.elements[index][0]
            # Actualiza self.elements[index][0] con new_priority.
            self.elements[index][0] = new_priority
            # Ejecuta esta rama cuando se cumple: new_priority > previous_priority.
            if new_priority > previous_priority:
                # Hace bajar el elemento si alguno de sus hijos debe quedar por encima de él.
                self.sink(index)
            # Ejecuta esta rama cuando se cumple: new_priority < previous_priority.
            elif new_priority < previous_priority:
                # Hace subir el elemento si su prioridad debe estar por encima de la de su padre.
                self.float(index)

# h = HeapMin()


# vec = [7, 17, 4, 5, 7, 0, 1, 100, 44, 55]
# h.elements = vec
# h.convert_to_heap()
# vector = h.heap_sort()


# h.add_element(15)
# h.add_element(5)
# h.add_element(52)

# h.add_element(13)
# h.add_element(281)
# h.add_element(1)
# h.add_element(14)
# h.add_element(10)
# h.add_element(5)

# print(h.elements)
# input()
# print()
# while h.size() > 0:
#     print(h.delete_element())


# h.arrive('empleados doc', 1)
# h.arrive('gerente 1 doc', 3)
# h.arrive(100, 1)
# h.arrive(54, 1)
# h.arrive(70, 1)
# h.arrive(0, 2)
# h.arrive(-1, 3)

# h.add_element(5)
# h.add_element(52)

# h.add_element(52)
# h.add_element(15)
# h.add_element(5)
# h.add_element(52)


# while h.size() > 0:
#     priority, value = h.attention()
#     print(value)

# print()
# print(h.elements)
