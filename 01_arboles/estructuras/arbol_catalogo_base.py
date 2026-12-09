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

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):
    from arbol_avl_catalogos import BinaryTree

class ArbolBase(BinaryTree):
    """
    BinaryTree de tree.py con una única corrección: delete_node.
    En el original, cuando el nodo a eliminar tiene dos hijos, se copia la clave del
    reemplazo (root.value = aux.value) pero no sus datos (other_values), y los datos
    quedan mezclados. Acá se copian también.
    """

    # Borra una clave y devuelve (clave quitada, ficha quitada). Cuando reemplaza un nodo con dos
    # hijos, mueve también su ficha para no mezclar los datos.
    def delete_node(self, value):
        # Busca y extrae el mayor nodo de la rama izquierda para usarlo como reemplazo al borrar un
        # nodo con dos hijos.
        def reemplazo(root):
            if root.right is None:
                return root.left, root
            root.right, aux = reemplazo(root.right)
            return root, aux

        # Hace el borrado dentro de una rama. Conserva juntos el nombre y su ficha para que no
        # terminen asociados a criaturas o Pokémon diferentes.
        def eliminar(root, value):
            x = None
            otros = None
            if root is not None:
                if value < root.value:
                    root.left, x, otros = eliminar(root.left, value)
                elif value > root.value:
                    root.right, x, otros = eliminar(root.right, value)
                else:
                    x = root.value
                    otros = root.other_values
                    if root.left is None:
                        return root.right, x, otros
                    elif root.right is None:
                        return root.left, x, otros
                    else:
                        root.left, aux = reemplazo(root.left)
                        root.value = aux.value
                        # La clave del reemplazo y su ficha viajan juntas. Esta es la diferencia
                        # importante respecto del borrado que copiaba sólo el nombre.
                        root.other_values = aux.other_values
                root = self.auto_balance(root)
                self.update_height(root)
            return root, x, otros

        self.root, x, otros = eliminar(self.root, value)
        return x, otros
