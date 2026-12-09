# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/tree.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Implementa nodos y un árbol binario de búsqueda con balanceo AVL.
# Origen: tree.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.


# Carga Any, Optional desde typing para reutilizar sus operaciones.
from typing import Any, Optional

# Carga Queue desde queue_ para reutilizar sus operaciones.
from cola_recorridos import Queue
# Nodo del árbol: guarda clave, datos, hijos izquierdo/derecho y altura.
class Node():

    # Inicializa los atributos que usará cada nueva instancia de Node.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def __init__(self, value=None, other_values=None):
        # Actualiza la clave o valor del nodo con value.
        self.value = value
        # Inicializa este enlace sin nodo asociado; None indica que está vacío.
        # Actualiza el hijo izquierdo con None, que indica ausencia de dato o de nodo.
        self.left = None
        # Inicializa este enlace sin nodo asociado; None indica que está vacío.
        # Actualiza el hijo derecho con None, que indica ausencia de dato o de nodo.
        self.right = None
        # Actualiza los datos adicionales asociados a la clave del nodo con other_values.
        self.other_values = other_values
        # Actualiza la altura guardada del nodo con 0.
        self.height = 0

    # Define el texto que devuelve str() y que muestra print() para este objeto.
    def __str__(self):
        # Entrega a quien llamó la función la clave o valor del nodo de self.
        return self.value


# Árbol binario de búsqueda AVL; conserva la raíz y las operaciones de sus nodos.
class BinaryTree():

    # Inicializa los atributos que usará cada nueva instancia de BinaryTree.
    def __init__(self):
        # Inicializa este enlace sin nodo asociado; None indica que está vacío.
        # Un árbol recién creado no tiene raíz: None representa el árbol vacío.
        self.root = None

    # Devuelve la altura guardada; para un subárbol vacío devuelve -1.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def height(self, root):
        # Caso base: el subárbol vacío detiene esta rama de la recursión.
        # Si root no existe, aplica el caso vacío o el final de esta búsqueda.
        if root is None:
            # Entrega a quien llamó la función -1.
            return -1
        else:
            # Entrega a quien llamó la función la altura guardada del nodo de root.
            return root.height

    # Actualiza la altura a uno más que la mayor altura de sus dos hijos.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def update_height(self, root):
        # Procesa sólo nodos existentes; None representa un subárbol vacío.
        # Continúa sólo si root contiene un dato o nodo existente.
        if root is not None:
            # Guarda en left_height el resultado de self.height con los argumentos indicados.
            left_height = self.height(root.left)
            # Guarda en right_height el resultado de self.height con los argumentos indicados.
            right_height = self.height(root.right)
            # Actualiza la altura guardada del nodo con una unidad más que la altura máxima de sus
            # hijos.
            root.height = (left_height if left_height > right_height else right_height) + 1

    # Inserta por comparación de claves y aplica balanceo AVL al volver de la recursión.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    # Parámetro other_value: información adicional asociada a la clave del nodo.
    def insert_node(self, value: Any, other_value=None) -> None:

        # Desciende hasta un lugar vacío, crea el nodo y recompone el subárbol balanceado.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        # Parámetro value: valor que se almacena, busca o elimina según la operación.
        # Parámetro other_value: información adicional asociada a la clave del nodo.
        def __insert_node(root, value, other_value=None):
            # Caso base: el subárbol vacío detiene esta rama de la recursión.
            # Si root no existe, aplica el caso vacío o el final de esta búsqueda.
            if root is None:
                # print(f'lugar vacio insertar {value}')
                # Guarda en root el resultado de Node con los argumentos indicados.
                root = Node(value, other_value)
            # La clave buscada es menor: continúa por el subárbol izquierdo.
            elif value < root.value:
                # print(f'ir a la izquierda de {root.value}')
                # Actualiza el hijo izquierdo con el resultado de __insert_node con los argumentos
                # indicados.
                root.left = __insert_node(root.left, value, other_value)
            else:
                # print(f'ir a la derecha de {root.value}')
                # Actualiza el hijo derecho con el resultado de __insert_node con los argumentos
                # indicados.
                root.right = __insert_node(root.right, value, other_value)

            # Guarda en root el resultado de self.auto_balance con los argumentos indicados.
            root = self.auto_balance(root)
            # Recalcula la altura porque los enlaces del subárbol pudieron cambiar.
            self.update_height(root)
            # Entrega a quien llamó la función root.
            return root

        # Actualiza la raíz del árbol con el resultado de __insert_node con los argumentos indicados.
        self.root = __insert_node(self.root, value, other_value)

    # Busca la clave, elimina el nodo y devuelve la clave y sus datos; rebalancea el árbol.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def delete_node(self, value: Any) -> Optional[Any]:
        # Extrae el mayor nodo del subárbol izquierdo como reemplazo de un nodo con dos hijos.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __replace(root):
            # print(root.value)
            # Guarda en aux None, que indica ausencia de dato o de nodo.
            aux = None
            # Si root.right no existe, aplica el caso vacío o el final de esta búsqueda.
            if root.right is None:
                # print('mayor encontrado')
                # Devuelve juntos, en este orden: root.left, root.
                return root.left, root
            else:
                # print('segui buscando a la derecha')
                # Desempaqueta el resultado en root.right, aux, respetando ese mismo orden.
                root.right, aux = __replace(root.right)
            # Devuelve juntos, en este orden: root, aux.
            return root, aux

        # Resuelve los casos de cero, uno o dos hijos y devuelve la nueva raíz del subárbol.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        # Parámetro value: valor que se almacena, busca o elimina según la operación.
        def __delete_node(root, value):
            # Guarda en x None, que indica ausencia de dato o de nodo.
            x = None
            # Guarda en other_value None, que indica ausencia de dato o de nodo.
            other_value = None
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                # La clave buscada es menor: continúa por el subárbol izquierdo.
                if value < root.value:
                    # print('ir a la izq')
                    # input()
                    # Desempaqueta el resultado en root.left, x, other_value, respetando ese mismo
                    # orden.
                    root.left, x, other_value = __delete_node(root.left,value)
                # Ejecuta esta rama cuando se cumple: value > root.value.
                elif value > root.value:
                    # print('ir a la derecha')
                    # input()
                    # Desempaqueta el resultado en root.right, x, other_value, respetando ese mismo
                    # orden.
                    root.right, x, other_value = __delete_node(root.right, value)
                else:
                    # print('valor encontrado')
                    # input()
                    # Guarda en x la clave o valor del nodo de root.
                    x = root.value
                    # Guarda en other_value los datos adicionales asociados a la clave del nodo de root.
                    other_value = root.other_values
                    # Guarda en aux None, que indica ausencia de dato o de nodo.
                    aux = None
                    # Si root.left no existe, aplica el caso vacío o el final de esta búsqueda.
                    if root.left is None:
                        # print('no tiene hijo izquierdo')
                        # input()
                        # Devuelve juntos, en este orden: root.right, x, other_value.
                        return root.right, x, other_value
                    # Si root.right no existe, aplica el caso vacío o el final de esta búsqueda.
                    elif root.right is None:
                        # print('no tiene hijo derecho')
                        # input()
                        # Devuelve juntos, en este orden: root.left, x, other_value.
                        return root.left, x, other_value
                    else:
                        # print('buscar remplazo')
                        # input()
                        # Desempaqueta el resultado en root.left, aux, respetando ese mismo orden.
                        root.left, aux = __replace(root.left)
                        # Actualiza la clave o valor del nodo con la clave o valor del nodo de aux.
                        root.value = aux.value
                        # La clave y sus datos deben pertenecer al mismo registro.
                        # Actualiza los datos adicionales asociados a la clave del nodo con los datos
                        # adicionales asociados a la clave del nodo de aux.
                        root.other_values = aux.other_values

            # Guarda en root el resultado de self.auto_balance con los argumentos indicados.
            root = self.auto_balance(root)
            # Recalcula la altura porque los enlaces del subárbol pudieron cambiar.
            self.update_height(root)
            # Devuelve juntos, en este orden: root, x, other_value.
            return root, x, other_value

        # Guarda en other_value None, que indica ausencia de dato o de nodo.
        other_value = None
        # Desempaqueta el resultado en self.root, x, other_value, respetando ese mismo orden.
        self.root, x, other_value = __delete_node(self.root, value)

        # Devuelve juntos, en este orden: x, other_value.
        return x, other_value

    # Busca un valor según las comparaciones y devuelve su nodo o su posición, según la estructura.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def search(self, value) -> Optional[Any]:
        # Compara con la raíz y continúa sólo por el hijo donde podría estar la clave.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        # Parámetro value: valor que se almacena, busca o elimina según la operación.
        def __search(root, value):
            # Guarda en aux None, que indica ausencia de dato o de nodo.
            aux = None
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:

                # Ejecuta esta rama cuando se cumple: root.value == value.
                if root.value == value:
                    # Guarda en aux root.
                    aux = root
                # La clave buscada es menor: continúa por el subárbol izquierdo.
                elif value < root.value:
                    # Guarda en aux el resultado de __search con los argumentos indicados.
                    aux = __search(root.left, value)
                # Ejecuta esta rama cuando se cumple: value > root.value.
                elif value > root.value:
                    # Guarda en aux el resultado de __search con los argumentos indicados.
                    aux = __search(root.right, value)

            # Entrega a quien llamó la función aux.
            return aux


        # Guarda en node el resultado de __search con los argumentos indicados.
        node = __search(self.root, value)

        # Entrega a quien llamó la función node.
        return node

    # Compara las alturas de los hijos y elige una rotación cuando la diferencia es dos.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def auto_balance(self, root):
        # Procesa sólo nodos existentes; None representa un subárbol vacío.
        # Continúa sólo si root contiene un dato o nodo existente.
        if root is not None:
            # Ejecuta esta rama cuando se cumple: self.height(root.left) - self.height(root.right) == 2.
            if self.height(root.left) - self.height(root.right) == 2:
                # Ejecuta esta rama cuando se cumple: self.height(root.left.left) >=
                # self.height(root.left.right).
                if self.height(root.left.left) >= self.height(root.left.right):
                    # Guarda en root el resultado de self.simple_rotation con los argumentos indicados.
                    root = self.simple_rotation(root, True)
                else:
                    # Guarda en root el resultado de self.double_rotation con los argumentos indicados.
                    root = self.double_rotation(root, True)
            # Ejecuta esta rama cuando se cumple: self.height(root.right) - self.height(root.left) == 2.
            elif self.height(root.right) - self.height(root.left) == 2:
                # Ejecuta esta rama cuando se cumple: self.height(root.right.right) >=
                # self.height(root.right.left).
                if self.height(root.right.right) >= self.height(root.right.left):
                    # Guarda en root el resultado de self.simple_rotation con los argumentos indicados.
                    root = self.simple_rotation(root, False)
                else:
                    # Guarda en root el resultado de self.double_rotation con los argumentos indicados.
                    root = self.double_rotation(root, False)
        # Entrega a quien llamó la función root.
        return root

    # Reacomoda una rama a derecha o izquierda y actualiza las alturas.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    # Parámetro control: indicador booleano que selecciona una rama o permite continuar un ciclo.
    def simple_rotation(self, root, control):
        # Ejecuta esta rama cuando se cumple: control.
        if control: # rotaicon hacia la derecha
            # Guarda en aux el hijo izquierdo de root.
            aux = root.left
            # Actualiza el hijo izquierdo con el hijo derecho de aux.
            root.left = aux.right
            # Actualiza el hijo derecho con root.
            aux.right = root
        else: # rotacion hacia la izquierda
            # Guarda en aux el hijo derecho de root.
            aux = root.right
            # Actualiza el hijo derecho con el hijo izquierdo de aux.
            root.right = aux.left
            # Actualiza el hijo izquierdo con root.
            aux.left = root

        # Recalcula la altura porque los enlaces del subárbol pudieron cambiar.
        self.update_height(root)
        # Recalcula la altura porque los enlaces del subárbol pudieron cambiar.
        self.update_height(aux)
        # Guarda en root aux.
        root = aux
        # Entrega a quien llamó la función root.
        return root

    # Combina dos rotaciones simples para corregir un desequilibrio en zigzag.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    # Parámetro control: indicador booleano que selecciona una rama o permite continuar un ciclo.
    def double_rotation(self, root, control):
        # Ejecuta esta rama cuando se cumple: control.
        if control: # rotacion doble a la derecha
            # Actualiza el hijo izquierdo con el resultado de self.simple_rotation con los argumentos
            # indicados.
            root.left = self.simple_rotation(root.left, False)
            # Guarda en root el resultado de self.simple_rotation con los argumentos indicados.
            root = self.simple_rotation(root, True)
        else: # rotacion doble izquierda
            # Actualiza el hijo derecho con el resultado de self.simple_rotation con los argumentos
            # indicados.
            root.right = self.simple_rotation(root.right, True)
            # Guarda en root el resultado de self.simple_rotation con los argumentos indicados.
            root = self.simple_rotation(root, False)
        # Entrega a quien llamó la función root.
        return root

    # Visita izquierda, raíz y derecha: las claves salen en orden ascendente.
    def inorden(self) -> None:

        # Procesa recursivamente el hijo izquierdo, el nodo actual y el hijo derecho.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __inorden(root):
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # print(f'anda a la izquierda de {root.value}')
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __inorden(root.left)
            # print(f'procesa nodo actual')
            print(root.value, root.height)
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # print(f'anda a a derecha de {root.value}')
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __inorden(root.right)

        # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos indicados.
        __inorden(self.root)

    # En este archivo recorre derecha, raíz e izquierda: produce orden descendente.
    def postorden(self) -> None:

        # Visita derecha, raíz e izquierda; pese al nombre, no es el postorden convencional.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __postorden(root):
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __postorden(root.right)
            print(root.value)
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __postorden(root.left)

        # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos indicados.
        __postorden(self.root)

    # Visita raíz, izquierda y derecha para mostrar la estructura desde arriba.
    def preorden(self) -> None:
        # Procesa primero el nodo actual y después sus hijos izquierdo y derecho.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __preorden(root):
            print(root.value)
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __preorden(root.left)
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __preorden(root.right)

        # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos indicados.
        __preorden(self.root)

    # Encola la raíz y procesa sus hijos por niveles con una cola FIFO.
    def by_level(self) -> None:

        # Guarda en pendings una cola FIFO vacía para procesar los pendientes por orden de llegada.
        pendings = Queue()

        # Continúa sólo si self.root contiene un dato o nodo existente.
        if self.root is not None:
            # Incorpora el dato a pendings; se atiende según el orden o la prioridad de esa estructura.
            pendings.arrive(self.root)
            # print(f'queue')
            # pendings.show()
            # input()
            # Repite el bloque mientras se cumpla pendings.size() > 0.
            while pendings.size() > 0:
                # Guarda en node el próximo dato que atiende pendings según el orden de esa estructura.
                node = pendings.attention()
                print(node.value)
                # input()
                # Continúa sólo si node.left contiene un dato o nodo existente.
                if node.left is not None:
                    # Incorpora el dato a pendings; se atiende según el orden o la prioridad de esa
                    # estructura.
                    pendings.arrive(node.left)
                # Continúa sólo si node.right contiene un dato o nodo existente.
                if node.right is not None:
                    # Incorpora el dato a pendings; se atiende según el orden o la prioridad de esa
                    # estructura.
                    pendings.arrive(node.right)
                # print(f'queue ')
                # pendings.show()
                # input()

    # Filtra villanos durante el recorrido inorden; la versión base original no llama al auxiliar.
    def inorden_villain(self) -> None:

        # Recorre izquierda y derecha e imprime sólo los nodos marcados como villanos.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __inorden_villain(root):
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __inorden_villain(root.left)
            # Ejecuta esta rama cuando se cumple: root.other_values['is_villain'].
            if root.other_values['is_villain']:
                print(root.value)
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __inorden_villain(root.right)

    # Recorre derecha, raíz e izquierda e imprime sólo héroes, en orden descendente.
    def postorden_hero(self):

        # Filtra héroes durante un recorrido descendente.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __postorden_hero(root):
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __postorden_hero(root.right)
            # Ejecuta esta rama cuando se cumple: not root.other_values['is_villain'].
            if not root.other_values['is_villain']:
                print(root.value)
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __postorden_hero(root.left)

        # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos indicados.
        __postorden_hero(self.root)

    # Imprime héroes cuyo nombre comienza con el prefijo indicado.
    def inorden_hero_star_with(self, prefix: str) -> None:

        # Recorre en inorden y combina el filtro de héroe con el de prefijo.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __inorden_hero_star_with(root, prefix):
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __inorden_hero_star_with(root.left, prefix)
            # Ejecuta esta rama cuando se cumple: root.value.startswith(prefix) and (not
            # root.other_values['is_villain']).
            if root.value.startswith(prefix) and not root.other_values['is_villain']:
                print(root.value)
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __inorden_hero_star_with(root.right, prefix)

        # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos indicados.
        __inorden_hero_star_with(self.root, prefix)

    # Imprime nombres que contienen el fragmento buscado durante un recorrido completo.
    def proxy_search(self, prefix: str) -> None:

        # Recorre todos los nodos para comprobar coincidencias parciales.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __proxy_search(root, prefix):
            # Continúa sólo si root.left contiene un dato o nodo existente.
            if root.left is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __proxy_search(root.left, prefix)
            # Ejecuta esta rama cuando se cumple: prefix in root.value.lower().
            if prefix in root.value.lower():
                print(root.value)
            # Continúa sólo si root.right contiene un dato o nodo existente.
            if root.right is not None:
                # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos
                # indicados.
                __proxy_search(root.right, prefix)

        # Llamada recursiva o auxiliar: continúa el trabajo sobre la rama y los argumentos indicados.
        __proxy_search(self.root, prefix)

    # Cuenta recursivamente los nodos cuyo indicador is_villain es falso.
    def count_heroes(self) -> None:
        # Suma los héroes del subárbol izquierdo, el actual y el derecho.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def __count_heroes(root):
            # Guarda en count 0.
            count = 0
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                # Continúa sólo si root.left contiene un dato o nodo existente.
                if root.left is not None:
                    # Suma __count_heroes(root.left) en count para acumular el resultado.
                    count += __count_heroes(root.left)
                # Ejecuta esta rama cuando se cumple: not root.other_values['is_villain'].
                if not root.other_values['is_villain']:
                    # Incrementa count en uno por el elemento que acaba de cumplir la condición.
                    count += 1
                # Continúa sólo si root.right contiene un dato o nodo existente.
                if root.right is not None:
                    # Suma __count_heroes(root.right) en count para acumular el resultado.
                    count += __count_heroes(root.right)
            # Entrega a quien llamó la función count.
            return count

        # Guarda en count el resultado de __count_heroes con los argumentos indicados.
        count = __count_heroes(self.root)
        # Entrega a quien llamó la función count.
        return count

# class Persona:

#     def __init__(self, nom, ape, dni):
#         self.nom = nom
#         self.ape = ape
#         self.dni = dni

#     def __str__(self):
#         return f"{self.ape} {self.nom} {self.dni}"

# Guarda en arbol un árbol nuevo, inicialmente vacío.
arbol = BinaryTree()
# arbol_ape = BinaryTree()

# p1 = Persona('Pepito', 'Gonzalez', 23)
# p2 = Persona('Pepito', 'Perez', 24)
# p3 = Persona('Pepito', 'Garcia', 25)
# p4 = Persona('Pepito', 'Casanova', 26)

# arbol.insert_node(p1.dni, p1)
# arbol.insert_node(p2.dni, p2)
# arbol.insert_node(p3.dni, p3)
# arbol.insert_node(p4.dni, p4)

# arbol_ape.insert_node(p1.ape, p1)
# arbol_ape.insert_node(p2.ape, p2)
# arbol_ape.insert_node(p3.ape, p3)
# arbol_ape.insert_node(p4.ape, p4)
# arbol.insert_node('B')
# arbol.insert_node('W')
# arbol.insert_node('V')
# arbol.insert_node('F')
# arbol.insert_node('P')
# arbol.insert_node('R')
# Recorre range(1, 13); en cada vuelta i recibe el elemento correspondiente.
for i in range (1, 13):
    # Inserta la clave i y, si se indica, conserva sus datos asociados en el árbol.
    arbol.insert_node(i)

# arbol.inorden()
# print()
# arbol.root = arbol.auto_balance(arbol.root)


# arbol.by_level()

# print(arbol.root.right.left.value)

# Solicita eliminar la clave indicada y reconecta el árbol según el caso de sus hijos.
arbol.delete_node(12)
# Solicita eliminar la clave indicada y reconecta el árbol según el caso de sus hijos.
arbol.delete_node(11)
# Solicita eliminar la clave indicada y reconecta el árbol según el caso de sus hijos.
arbol.delete_node(9)

arbol.preorden()



# print()
# print('eliminar', arbol.delete_node('F'))
# print()
# arbol.inorden()

# aux = arbol.search(26)
# if aux is not None:
#     print(f'valor encontrado {aux.other_values}')
# else:
#     print('no encontrado')

# aux = arbol_ape.search('Gonzalez')
# if aux is not None:
#     print(f'valor encontrado {aux.other_values}')
# else:
#     print('no encontrado')
