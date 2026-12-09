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
# AVL: al insertar, gira ramas demasiado inclinadas para mantenerlas de altura parecida.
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
            self.height = 0

    # Empieza con self.root=None: todavía no existe una raíz ni hay datos guardados.
    def __init__(self):
        self.root = None

    # Devuelve la altura guardada en el nodo. Aquí se cuentan conexiones: un árbol vacío vale -1 y
    # una hoja vale 0.
    def height(self, root):
        if root is None:
            return -1
        else:
            return root.height

    # Después de cambiar hijos, vuelve a calcular la altura: la mayor altura de los dos hijos más
    # uno por este nivel.
    def update_height(self, root):
        if root is not None:
            left_height = self.height(root.left)
            right_height = self.height(root.right)
            root.height = max(left_height, right_height) + 1

    # Reacomoda los enlaces de una rama para que deje de estar demasiado inclinada. control=True
    # mueve hacia la derecha; False, hacia la izquierda. No cambia el orden de las claves.
    def simple_rotation(self, root, control):
        if control:
            aux = root.left
            root.left = aux.right
            aux.right = root
        else:
            aux = root.right
            root.right = aux.left
            aux.left = root
        self.update_height(root)
        self.update_height(aux)
        root = aux
        return root

    # Corrige una rama que creció en zigzag. Hace dos movimientos simples: primero en un hijo y
    # después en la raíz de esa rama.
    def double_rotation(self, root, control):
        if control:
            root.left = self.simple_rotation(root.left, False)
            root = self.simple_rotation(root, True)
        else:
            root.right = self.simple_rotation(root.right, True)
            root = self.simple_rotation(root, False)
        return root

    # Compara cuánto creció cada lado. Si un lado lleva dos niveles de ventaja, elige el movimiento
    # necesario para equilibrarlo.
    def balancing(self, root):
        if root is not None:
            if self.height(root.left) - self.height(root.right) == 2:
                if self.height(root.left.left) >= self.height(root.left.right):
                    root = self.simple_rotation(root, True)
                else:
                    root = self.double_rotation(root, True)
            elif self.height(root.right) - self.height(root.left) == 2:
                if self.height(root.right.right) >= self.height(root.right.left):
                    root = self.simple_rotation(root, False)
                else:
                    root = self.double_rotation(root, False)
        return root

    # Recibe una clave y, si se indica, una ficha. Busca el lugar que corresponde y guarda el
    # registro sin perder el orden del árbol.
    def insert_node(self, value, other_value=None):
        # Baja por una rama hasta encontrar un espacio vacío. Devuelve la nueva raíz de esa rama
        # para que el padre siga conectado correctamente.
        def __insert(root, value, other_value=None):
            if root is None:
                return BinaryTree.__Node(value, other_value=other_value)
            elif value < root.value:
                root.left = __insert(root.left, value, other_value)
            else:
                root.right = __insert(root.right, value, other_value)
            # Después de la inserción revisamos si la rama quedó inclinada y la acomodamos. La
            # eliminación recibida no repite esta reparación en todos los niveles.
            root = self.balancing(root)
            self.update_height(root)
            return root

        self.root = __insert(self.root, value, other_value)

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

    # Recibe un comienzo de nombre y devuelve las fichas que empiezan con ese texto. No busca en
    # cualquier posición ni corrige errores de escritura.
    def proximity_search(self, search_value):
        resultados = []

        # Revisa cada nombre y agrega su ficha a la lista de coincidencias si empieza con el texto
        # buscado.
        def __proximity_search(root, search_value):
            if root is not None:
                __proximity_search(root.left, search_value)
                if root.value.startswith(search_value):
                    resultados.append(root.other_value)
                __proximity_search(root.right, search_value)

        if self.root is not None:
            __proximity_search(self.root, search_value)

        return resultados

    # Muestra la raíz, después sus hijos y luego sus nietos. Una cola guarda qué nodos faltan
    # visitar para conservar ese orden.
    def by_level(self):
        pendientes = Queue()
        if self.root is not None:
            pendientes.arrive(self.root)

        while pendientes.size() > 0:
            node = pendientes.attention()
            print(f"nivel {node.height}", node.value)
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
            extra_data_delete = None
            if root is not None:
                if root.value > value:
                    root.left, value_delete, extra_data_delete = __delete(root.left, value)
                elif root.value < value:
                    root.right, value_delete, extra_data_delete = __delete(root.right, value)
                else:
                    value_delete = root.value
                    extra_data_delete = root.other_value
                    if root.left is None:
                        return root.right, value_delete, extra_data_delete
                    elif root.right is None:
                        return root.left, value_delete, extra_data_delete
                    else:
                        root.left, replace_node = __replace(root.left)
                        root.value = replace_node.value
                        root.other_value = replace_node.other_value
                    root = self.balancing(root)
                    self.update_height(root)
            return root, value_delete, extra_data_delete

        delete_value = None
        delete_extra_value = None
        if self.root is not None:
            self.root, delete_value, delete_extra_value = __delete(self.root, value)
        return delete_value, delete_extra_value
