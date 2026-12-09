# ESTRUCTURA AUXILIAR
# Árbol: guardar y buscar por una clave
#
# PARA QUÉ SIRVE
# Cada nodo es una casilla que guarda una clave y enlaces a dos hijos. root es la casilla inicial;
# left lleva al hijo izquierdo; right, al derecho; value es la clave.
#
# CÓMO LEERLA
# Para buscar se compara la clave: si es menor, se sigue por la izquierda; si es mayor, por la
# derecha. other_value u other_values guardan la ficha asociada, como los datos de un Pokémon.
#

from cola import Queue

class BinaryTree:

    class __Node:
        # Prepara una casilla del árbol: su valor, sus hijos y la ficha asociada. Un hijo en None
        # significa que por ese lado no hay otro nodo.
        def __init__(self, value, left=None, right=None, other_value=None):
            self.value = value
            self.left = left
            self.right = right
            self.other_value = other_value

    # Empieza con self.root=None: todavía no existe una raíz ni hay datos guardados.
    def __init__(self):
        self.root = None

    # Recibe una clave y, si se indica, una ficha. Busca el lugar que corresponde y guarda el
    # registro sin perder el orden del árbol.
    def insert_node(self, value, other_value=None):
        print(f'Insertando {value}')
        # Baja por una rama hasta encontrar un espacio vacío. Devuelve la nueva raíz de esa rama
        # para que el padre siga conectado correctamente.
        def __insert(root, value, other_value=None):
            if root is None:
                return BinaryTree.__Node(value, other_value=other_value)
            elif value < root.value:
                root.left = __insert(root.left, value, other_value)
            else:
                root.right = __insert(root.right, value, other_value)
            return root

        self.root = __insert(self.root, value, other_value)

    # Mide la rama más larga contando nodos: vacío vale 0, una hoja vale 1 y cada nivel agrega uno.
    def height(self, node):
        if node is None:
            return 0
        else:
            left_height = self.height(node.left)
            right_height = self.height(node.right)
            return max(left_height, right_height) + 1

    # Mide sólo el árbol que cuelga a la izquierda de la raíz. Si el árbol entero está vacío,
    # devuelve cero.
    def left_height(self):
        return self.height(self.root.left) if self.root else 0

    # Mide sólo el árbol que cuelga a la derecha de la raíz. Si el árbol entero está vacío, devuelve
    # cero.
    def right_height(self):
        return self.height(self.root.right) if self.root else 0

    # Recibe la clave que queremos encontrar. Devuelve su nodo completo para leer o modificar la
    # ficha, o None si no existe.
    def search(self, key):
        # Compara la clave con la del nodo actual y elige una sola rama. Si encuentra la clave,
        # devuelve el nodo; si llega a un espacio vacío, no hay coincidencia.
        def __search(root, key):
            if root is not None:
                if root.value == key:
                    return root
                elif key < root.value:
                    return __search(root.left, key)
                else:
                    return __search(root.right, key)
        aux = None
        if self.root is not None:
            aux = __search(self.root, key)
        return aux

    # Muestra el nodo actual antes de sus hijos. Con raíz 10 y dos hijos 5 y 15, se lee 10, 5, 15.
    def preorden(self):
        # Repite el recorrido en cada rama: primero el nodo actual, después su izquierda y su
        # derecha.
        def __preorden(root):
            if root is not None:
                print(root.value)
                __preorden(root.left)
                __preorden(root.right)

        if self.root is not None:
            __preorden(self.root)

    # Cuenta los nodos cuya ficha tiene is_hero=True. Devuelve una cantidad; no imprime una lista de
    # nombres.
    def contar_super_heroes(self):
        # Cada héroe aporta uno. Se suman los de la rama izquierda y derecha para formar el total.
        def __contar_super_heroes(root):
            counter = 0
            if root is not None:
                if root.other_value.get('is_hero') is True:
                    counter = 1
                counter += __contar_super_heroes(root.left)
                counter += __contar_super_heroes(root.right)
            return counter

        return __contar_super_heroes(self.root)

    # Muestra primero la izquierda, luego el nodo actual y después la derecha. Si el árbol está bien
    # ordenado, salen las claves de menor a mayor.
    def inorden(self):
        # Hace el mismo orden en cada rama: izquierda, nodo actual y derecha.
        def __inorden(root):
            if root is not None:
                __inorden(root.left)
                print(root.value)
                __inorden(root.right)

        if self.root is not None:
            __inorden(self.root)

    # OJO CON EL NOMBRE: esta implementación muestra derecha, nodo e izquierda. Produce orden
    # descendente; no es el postorden habitual (izquierda, derecha y nodo).
    def postorden(self):
        # Repite el orden descendente en cada rama: derecha, nodo actual e izquierda.
        def __postorden(root):
            if root is not None:
                __postorden(root.right)
                print(root.value)
                __postorden(root.left)

        if self.root is not None:
            __postorden(self.root)

    # Muestra de A a Z los personajes que no tienen is_hero=True en su ficha. En estos datos eso se
    # usa para identificar villanos.
    def inorden_villanos(self):
        # Visita todos los nombres en orden, pero sólo imprime los que no están marcados como
        # héroes.
        def __inorden_villanos(root):
            if root is not None:
                __inorden_villanos(root.left)
                if root.other_value.get('is_hero') is not True:
                    print(root.value)
                __inorden_villanos(root.right)

        if self.root is not None:
            __inorden_villanos(self.root)

    # Recibe un comienzo de nombre, por ejemplo C. Muestra sólo los héroes cuyo nombre empieza así.
    def inorden_superheros_start_with(self, start):
        # Comprueba dos cosas a la vez: que sea héroe y que el nombre empiece con el texto recibido.
        def __inorden_superheros_start_with(root, start):
            if root is not None:
                __inorden_superheros_start_with(root.left, start)
                if root.other_value.get('is_hero') is True and root.value.startswith(start):
                    print(root.value)
                __inorden_superheros_start_with(root.right, start)

        if self.root is not None:
            __inorden_superheros_start_with(self.root, start)

    # Muestra la raíz, después sus hijos y luego sus nietos. Una cola guarda qué nodos faltan
    # visitar para conservar ese orden.
    def by_level(self):
        pendientes = Queue()
        if self.root is not None:
            pendientes.arrive(self.root)

        while pendientes.size() > 0:
            node = pendientes.attention()
            print(node.value)
            if node.left is not None:
                pendientes.arrive(node.left)
            if node.right is not None:
                pendientes.arrive(node.right)

    # Recibe una clave. Para quitarla distingue si tiene cero, uno o dos hijos y vuelve a conectar
    # la rama que queda. La respuesta de esta versión se detalla en su return.
    def delete_node(self, value):
        # Busca el mayor de la rama izquierda: será el reemplazo del nodo con dos hijos. Lo saca de
        # su lugar anterior y devuelve la rama que queda y el nodo encontrado.
        def __replace(root):
            if root.right is None:
                return root.left, root
            else:
                root.right, replace_node = __replace(root.right)
                return root, replace_node

        # Busca la clave dentro de una rama y devuelve la rama ya modificada junto con el valor que
        # quitó. Así el padre puede actualizar su enlace.
        def __delete(root, value):
            value_delete = None
            if root is not None:
                if root.value > value:
                    root.left, value_delete = __delete(root.left, value)
                elif root.value < value:
                    root.right, value_delete = __delete(root.right, value)
                else:
                    value_delete = root.value
                    if root.left is None:
                        return root.right, value_delete
                    elif root.right is None:
                        return root.left, value_delete
                    else:
                        root.left, replace_node = __replace(root.left)
                        # LIMITACIÓN RECIBIDA: se copia el nombre de reemplazo, pero no su ficha
                        # other_value. En catálogos puede dejar un nombre asociado a datos que no le
                        # corresponden.
                        root.value = replace_node.value
                        return root, value_delete

            return root, value_delete

        delete_value = None
        if self.root is not None:
            self.root, delete_value = __delete(self.root, value)
        return delete_value
