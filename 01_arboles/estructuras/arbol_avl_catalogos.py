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

from typing import Any, Optional

from cola_recorridos import Queue
class Node():

    # Prepara una casilla del árbol: su valor, sus hijos y la ficha asociada. Un hijo en None
    # significa que por ese lado no hay otro nodo.
    def __init__(self, value=None, other_values=None):
        self.value = value
        self.left = None
        self.right = None
        self.other_values = other_values
        self.height = 0

    # Intenta representar el nodo usando su valor. Esta versión devuelve el valor sin convertirlo:
    # si no es texto, str(nodo) podría fallar.
    def __str__(self):
        return self.value

class BinaryTree():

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
            root.height = (left_height if left_height > right_height else right_height) + 1

    # Recibe una clave y, si se indica, una ficha. Busca el lugar que corresponde y guarda el
    # registro sin perder el orden del árbol.
    def insert_node(self, value: Any, other_value=None) -> None:

        # Baja por una rama hasta poder crear el nodo. Al volver, acomoda las ramas del AVL y
        # recalcula sus alturas.
        def __insert_node(root, value, other_value=None):
            if root is None:
                root = Node(value, other_value)
            elif value < root.value:
                root.left = __insert_node(root.left, value, other_value)
            else:
                root.right = __insert_node(root.right, value, other_value)

            root = self.auto_balance(root)
            self.update_height(root)
            return root

        self.root = __insert_node(self.root, value, other_value)

    # Recibe una clave. Para quitarla distingue si tiene cero, uno o dos hijos y vuelve a conectar
    # la rama que queda. La respuesta de esta versión se detalla en su return.
    def delete_node(self, value: Any) -> Optional[Any]:
        # Busca el mayor de la rama izquierda: será el reemplazo del nodo con dos hijos. Lo saca de
        # su lugar anterior y devuelve la rama que queda y el nodo encontrado.
        def __replace(root):
            aux = None
            if root.right is None:
                return root.left, root
            else:
                root.right, aux = __replace(root.right)
            return root, aux

        # Busca y quita el registro dentro de una rama. Devuelve la nueva raíz, la clave quitada y
        # su ficha; si no lo encuentra, la clave y la ficha son None.
        def __delete_node(root, value):
            x = None
            other_value = None
            if root is not None:
                if value < root.value:
                    root.left, x, other_value = __delete_node(root.left,value)
                elif value > root.value:
                    root.right, x, other_value = __delete_node(root.right, value)
                else:
                    x = root.value
                    other_value = root.other_values
                    aux = None
                    if root.left is None:
                        return root.right, x, other_value
                    elif root.right is None:
                        return root.left, x, other_value
                    else:
                        root.left, aux = __replace(root.left)
                        root.value = aux.value
                        # El reemplazo debe llevar su propia ficha además de su nombre: ambos forman
                        # el mismo registro.
                        root.other_values = aux.other_values

            root = self.auto_balance(root)
            self.update_height(root)
            return root, x, other_value

        other_value = None
        self.root, x, other_value = __delete_node(self.root, value)

        return x, other_value

    # Recibe la clave que queremos encontrar. Devuelve su nodo completo para leer o modificar la
    # ficha, o None si no existe.
    def search(self, value) -> Optional[Any]:
        # Compara la clave con la del nodo actual y elige una sola rama. Si encuentra la clave,
        # devuelve el nodo; si llega a un espacio vacío, no hay coincidencia.
        def __search(root, value):
            aux = None
            if root is not None:

                if root.value == value:
                    aux = root
                elif value < root.value:
                    aux = __search(root.left, value)
                elif value > root.value:
                    aux = __search(root.right, value)

            return aux

        node = __search(self.root, value)

        return node

    # Compara cuánto creció cada lado. Si hay dos niveles de diferencia, hace una rotación simple o
    # doble para que las búsquedas no queden en una rama muy larga.
    def auto_balance(self, root):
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

    # Muestra primero la izquierda, luego el nodo actual y después la derecha. Si el árbol está bien
    # ordenado, salen las claves de menor a mayor.
    def inorden(self) -> None:

        # Hace el mismo orden en cada rama: izquierda, nodo actual y derecha.
        def __inorden(root):
            if root.left is not None:
                __inorden(root.left)
            print(root.value, root.height)
            if root.right is not None:
                __inorden(root.right)

        __inorden(self.root)

    # OJO CON EL NOMBRE: esta implementación muestra derecha, nodo e izquierda. Produce orden
    # descendente; no es el postorden habitual (izquierda, derecha y nodo).
    def postorden(self) -> None:

        # Repite el orden descendente en cada rama: derecha, nodo actual e izquierda.
        def __postorden(root):
            if root.right is not None:
                __postorden(root.right)
            print(root.value)
            if root.left is not None:
                __postorden(root.left)

        __postorden(self.root)

    # Muestra el nodo actual antes de sus hijos. Con raíz 10 y dos hijos 5 y 15, se lee 10, 5, 15.
    def preorden(self) -> None:
        # Repite el recorrido en cada rama: primero el nodo actual, después su izquierda y su
        # derecha.
        def __preorden(root):
            print(root.value)
            if root.left is not None:
                __preorden(root.left)
            if root.right is not None:
                __preorden(root.right)

        __preorden(self.root)

    # Muestra la raíz, después sus hijos y luego sus nietos. Una cola guarda qué nodos faltan
    # visitar para conservar ese orden.
    def by_level(self) -> None:

        pendings = Queue()

        if self.root is not None:
            pendings.arrive(self.root)
            while pendings.size() > 0:
                node = pendings.attention()
                print(node.value)
                if node.left is not None:
                    pendings.arrive(node.left)
                if node.right is not None:
                    pendings.arrive(node.right)

    # Esta versión base define cómo listar villanos, pero le falta llamar a su función interna. Por
    # sí sola no imprime nada. El ejercicio de MCU define su propia versión que sí funciona.
    def inorden_villain(self) -> None:

        # Está preparada para visitar de A a Z e imprimir sólo los personajes con is_villain=True.
        def __inorden_villain(root):
            if root.left is not None:
                __inorden_villain(root.left)
            if root.other_values['is_villain']:
                print(root.value)
            if root.right is not None:
                __inorden_villain(root.right)

    # Muestra sólo los héroes en orden de Z a A. El nombre del método no corresponde al postorden
    # habitual.
    def postorden_hero(self):

        # Visita la derecha primero para ir de mayor a menor y omite los personajes marcados como
        # villanos.
        def __postorden_hero(root):
            if root.right is not None:
                __postorden_hero(root.right)
            if not root.other_values['is_villain']:
                print(root.value)
            if root.left is not None:
                __postorden_hero(root.left)

        __postorden_hero(self.root)

    # Recibe un prefijo, por ejemplo C. Muestra de A a Z sólo los héroes que empiezan con esas
    # letras.
    def inorden_hero_star_with(self, prefix: str) -> None:

        # Visita ambas ramas y sólo imprime el personaje si es héroe y cumple el comienzo de nombre
        # pedido.
        def __inorden_hero_star_with(root, prefix):
            if root.left is not None:
                __inorden_hero_star_with(root.left, prefix)
            if root.value.startswith(prefix) and not root.other_values['is_villain']:
                print(root.value)
            if root.right is not None:
                __inorden_hero_star_with(root.right, prefix)

        __inorden_hero_star_with(self.root, prefix)

    # Muestra nombres que contienen el texto buscado. Para ignorar mayúsculas, quien llama debe
    # pasar el texto en minúsculas porque sólo se convierte el nombre guardado.
    def proxy_search(self, prefix: str) -> None:

        # Revisa cada nombre de ambas ramas para encontrar el fragmento pedido, no sólo el comienzo.
        def __proxy_search(root, prefix):
            if root.left is not None:
                __proxy_search(root.left, prefix)
            if prefix in root.value.lower():
                print(root.value)
            if root.right is not None:
                __proxy_search(root.right, prefix)

        __proxy_search(self.root, prefix)

    # Devuelve cuántos personajes no están marcados como villanos. Cada nodo que cumple aporta uno.
    def count_heroes(self) -> None:
        # Suma los héroes de ambas ramas y, si corresponde, el personaje actual.
        def __count_heroes(root):
            count = 0
            if root is not None:
                if root.left is not None:
                    count += __count_heroes(root.left)
                if not root.other_values['is_villain']:
                    count += 1
                if root.right is not None:
                    count += __count_heroes(root.right)
            return count

        count = __count_heroes(self.root)
        return count

# DEMOSTRACIÓN DEL MÓDULO. Desde aquí se cargan datos de prueba. Estas líneas también se ejecutan al
# importar este archivo y pueden producir texto antes de la salida del ejercicio.
arbol = BinaryTree()

for i in range (1, 13):
    arbol.insert_node(i)

arbol.delete_node(12)
arbol.delete_node(11)
arbol.delete_node(9)

arbol.preorden()
