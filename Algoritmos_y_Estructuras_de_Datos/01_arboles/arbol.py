# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Árbol binario de búsqueda (ABB).
# Origen: codigo/arbol/arbol.py
#
# Objetivo: Define nodos, inserción, búsqueda, recorridos y eliminación. Las claves menores van a la
# izquierda; las mayores o iguales, a la derecha.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.


from cola import Queue

# Agrupa la raíz y las operaciones del árbol. Los nodos enlazan los subárboles izquierdo y derecho.
class BinaryTree:

    # Nodo interno: guarda una clave value, enlaces left/right e información adicional other_value.
    class __Node:
        # Inicializa value (clave), left/right (hijos) y other_value (datos). En el AVL también
        # guarda height=0 para una hoja.
        def __init__(self, value, left=None, right=None, other_value=None):
            self.value = value
            self.left = left
            self.right = right
            self.other_value = other_value

    # Inicializa un árbol vacío mediante root=None.
    def __init__(self):
        self.root = None

    # Inserta value como clave y other_value como información asociada. Modifica la raíz si hace
    # falta; no devuelve el nodo.
    def insert_node(self, value, other_value=None):
        print(f'Insertando {value}')
        # Desciende recursivamente hasta un enlace vacío, crea el nodo y devuelve la raíz
        # actualizada del subárbol.
        def __insert(root, value, other_value=None):
            if root is None:
                return BinaryTree.__Node(value, other_value=other_value)
            elif value < root.value:
                root.left = __insert(root.left, value, other_value)
            else:
                root.right = __insert(root.right, value, other_value)
            return root

        self.root = __insert(self.root, value, other_value)


    # Calcula la altura por recursión: un subárbol vacío vale 0 y una hoja vale 1 (cantidad de nodos
    # del camino más largo).
    def height(self, node):
        if node is None:
            return 0
        else:
            left_height = self.height(node.left)
            right_height = self.height(node.right)
            return max(left_height, right_height) + 1

    # Devuelve la altura del subárbol izquierdo; si el árbol está vacío, devuelve 0.
    def left_height(self):
        return self.height(self.root.left) if self.root else 0

    # Devuelve la altura del subárbol derecho; si el árbol está vacío, devuelve 0.
    def right_height(self):
        return self.height(self.root.right) if self.root else 0

    # Busca key aprovechando el orden del ABB; devuelve el nodo encontrado o None, sin contar
    # duplicados.
    def search(self, key):
        # Compara key con la clave actual y continúa por un solo hijo; retorna el nodo al coincidir
        # o None si agota la rama.
        def __search(root, key):
            if root is not None:
                if root.value == key:
                    # print('lo encontre')
                    return root
                elif key < root.value:
                    # print(f'buscalo a la izquierda de {root.value}')
                    return __search(root.left, key)
                else:
                    # print(f'buscalo a la derecha de {root.value}')
                    return __search(root.right, key)
            # else:
            #     print('no hay nada')
        aux = None
        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            aux = __search(self.root, key)
        return aux

    # Imprime en orden raíz, izquierda, derecha. Sirve para observar primero el nodo antes de
    # visitar sus descendientes.
    def preorden(self):
        # Visita el subárbol en preorden; None es el caso base que detiene la recursión.
        def __preorden(root):
            if root is not None:
                print(root.value)
                # print(f'izquierda de {root.value}')
                __preorden(root.left)
                # print(f'derecha de {root.value}')
                __preorden(root.right)

        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            __preorden(self.root)

    # Devuelve la cantidad de nodos cuyo diccionario other_value tiene is_hero igual a True.
    # Requiere diccionarios como datos.
    def contar_super_heroes(self):
        # Suma 1 si el nodo es héroe y acumula los resultados de ambos subárboles; un subárbol vacío
        # aporta 0.
        def __contar_super_heroes(root):
            counter = 0
            if root is not None:
                if root.other_value.get('is_hero') is True:
                    counter = 1
                counter += __contar_super_heroes(root.left)
                counter += __contar_super_heroes(root.right)
            return counter

        return __contar_super_heroes(self.root)

    # Imprime izquierda, raíz, derecha. En un ABB produce las claves en orden no decreciente.
    def inorden(self):
        # Recorre primero la izquierda, muestra la clave y luego recorre la derecha; no devuelve una
        # lista.
        def __inorden(root):
            if root is not None:
                __inorden(root.left)
                print(root.value)
                __inorden(root.right)

        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            __inorden(self.root)

    # ATENCIÓN: el nombre original es engañoso: recorre derecha, raíz, izquierda (inorden inverso),
    # no posorden.
    def postorden(self):
        # Imprime derecha, raíz, izquierda. El posorden convencional sería izquierda, derecha, raíz.
        def __postorden(root):
            if root is not None:
                __postorden(root.right)
                print(root.value)
                __postorden(root.left)

        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            __postorden(self.root)

    # Imprime en orden las claves cuyo is_hero no es True. Requiere other_value con método get.
    def inorden_villanos(self):
        # Recorre ambos hijos y muestra solo los nodos que no están marcados como héroes.
        def __inorden_villanos(root):
            if root is not None:
                __inorden_villanos(root.left)
                if root.other_value.get('is_hero') is not True:
                    print(root.value)
                __inorden_villanos(root.right)

        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            __inorden_villanos(self.root)

    # Imprime héroes cuyo nombre empieza con start. El prefijo distingue mayúsculas y minúsculas.
    def inorden_superheros_start_with(self, start):
        # Filtra cada nodo por is_hero y startswith durante un recorrido inorden.
        def __inorden_superheros_start_with(root, start):
            if root is not None:
                __inorden_superheros_start_with(root.left, start)
                if root.other_value.get('is_hero') is True and root.value.startswith(start):
                    print(root.value)
                __inorden_superheros_start_with(root.right, start)

        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            __inorden_superheros_start_with(self.root, start)

    # Imprime el árbol en amplitud con una cola FIFO: retira un nodo y encola sus hijos izquierdo y
    # derecho.
    def by_level(self):
        pendientes = Queue()
        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            pendientes.arrive(self.root)

        while pendientes.size() > 0:
            node = pendientes.attention()
            print(node.value)
            if node.left is not None:
                pendientes.arrive(node.left)
            if node.right is not None:
                pendientes.arrive(node.right)

    # Elimina una aparición de value y devuelve la clave retirada o None. ATENCIÓN: al reemplazar un
    # nodo con dos hijos no copia other_value.
    def delete_node(self, value):
        # Extrae el mayor nodo del subárbol izquierdo (predecesor). Devuelve la nueva raíz de ese
        # subárbol y el nodo extraído.
        def __replace(root):
            if root.right is None:
                # print(f'no tiene derecha es el mayor {root.value}')
                return root.left, root
            else:
                # print('seguir buscando nodo par remplaz+ar a la dercha')
                root.right, replace_node = __replace(root.right)
                return root, replace_node

        # Busca la clave y reconecta enlaces según tenga cero, uno o dos hijos. Devuelve el subárbol
        # actualizado y los datos eliminados.
        def __delete(root, value):
            value_delete = None
            if root is not None:
                if root.value > value:
                    # print(f'buscar  a la izquierda de {root.value}')
                    root.left, value_delete = __delete(root.left, value)
                elif root.value < value:
                    # print(f'buscar  a la derecha de {root.value}')
                    root.right, value_delete = __delete(root.right, value)
                else:
                    # print('valor encontrado')
                    value_delete = root.value
                    if root.left is None:
                        # print('a la izquierda no hay nada')
                        return root.right, value_delete
                    elif root.right is None:
                        # print('a la derecha  no hay nada')
                        return root.left, value_delete
                    else:
                        # print('tiene ambos hijos')
                        root.left, replace_node = __replace(root.left)
                        # ERROR PREVIO: se copia la clave del predecesor pero no sus datos
                        # other_value; la clave puede quedar asociada al registro equivocado.
                        root.value = replace_node.value
                        return root, value_delete
                
            return root, value_delete

        delete_value = None
        # La raíz None representa un árbol vacío; se evita comenzar el recorrido o la operación sin
        # nodos.
        if self.root is not None:
            self.root, delete_value = __delete(self.root, value)
        return delete_value

# tree = BinaryTree()

# tree.insert_node(19)
# tree.insert_node(7)
# tree.insert_node(31)
# tree.insert_node(11)
# tree.insert_node(10)
# tree.insert_node(45)
# tree.insert_node(22)
# tree.insert_node(27)

# pos = tree.search(27)
# if pos:
#     print('lo encontre', pos.value)
# else:
#     print('no esta')

# tree.delete_node(7)
# tree.delete_node(11)
# tree.delete_node(31)
# tree.delete_node(27)
# tree.delete_node(45)
# tree.delete_node(22)
# tree.delete_node(19)
# tree.delete_node(10)
# tree.insert_node(27)

# print(tree.delete_node(100))
# tree.preorden()

# print(tree.root.right)

# tree.by_level()
