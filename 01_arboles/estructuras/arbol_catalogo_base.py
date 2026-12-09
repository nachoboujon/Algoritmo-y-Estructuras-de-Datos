# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/arbol_base.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Extiende BinaryTree para conservar los datos al eliminar un nodo con dos hijos.
# Origen: arbol_base.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga contextlib para utilizar sus funciones en este archivo.
import contextlib
# Carga io para utilizar sus funciones en este archivo.
import io

# tree.py ejecuta código de prueba al importarse (imprime un preorden).
# Se silencia ese texto para no modificar el archivo del profe.
with contextlib.redirect_stdout(io.StringIO()):
    # Carga BinaryTree desde tree para reutilizar sus operaciones.
    from arbol_avl_catalogos import BinaryTree


# Especializa el árbol base para conservar los datos al eliminar nodos con dos hijos.
class ArbolBase(BinaryTree):
    """
    BinaryTree de tree.py con una única corrección: delete_node.
    En el original, cuando el nodo a eliminar tiene dos hijos, se copia la clave del
    reemplazo (root.value = aux.value) pero no sus datos (other_values), y los datos
    quedan mezclados. Acá se copian también.
    """

    # Busca la clave, elimina el nodo y devuelve la clave y sus datos; rebalancea el árbol.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def delete_node(self, value):
        # Extrae el predecesor (máximo del subárbol izquierdo) y devuelve el subárbol restante.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def reemplazo(root):
            # Si root.right no existe, aplica el caso vacío o el final de esta búsqueda.
            if root.right is None:
                # Devuelve juntos, en este orden: root.left, root.
                return root.left, root
            # Desempaqueta el resultado en root.right, aux, respetando ese mismo orden.
            root.right, aux = reemplazo(root.right)
            # Devuelve juntos, en este orden: root, aux.
            return root, aux

        # Busca y elimina el registro pedido; devuelve el resultado de la eliminación.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        # Parámetro value: valor que se almacena, busca o elimina según la operación.
        def eliminar(root, value):
            # Guarda en x None, que indica ausencia de dato o de nodo.
            x = None
            # Guarda en otros None, que indica ausencia de dato o de nodo.
            otros = None
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                # La clave buscada es menor: continúa por el subárbol izquierdo.
                if value < root.value:
                    # Desempaqueta el resultado en root.left, x, otros, respetando ese mismo orden.
                    root.left, x, otros = eliminar(root.left, value)
                # Ejecuta esta rama cuando se cumple: value > root.value.
                elif value > root.value:
                    # Desempaqueta el resultado en root.right, x, otros, respetando ese mismo orden.
                    root.right, x, otros = eliminar(root.right, value)
                else:
                    # Guarda en x la clave o valor del nodo de root.
                    x = root.value
                    # Guarda en otros los datos adicionales asociados a la clave del nodo de root.
                    otros = root.other_values
                    # Si root.left no existe, aplica el caso vacío o el final de esta búsqueda.
                    if root.left is None:
                        # Devuelve juntos, en este orden: root.right, x, otros.
                        return root.right, x, otros
                    # Si root.right no existe, aplica el caso vacío o el final de esta búsqueda.
                    elif root.right is None:
                        # Devuelve juntos, en este orden: root.left, x, otros.
                        return root.left, x, otros
                    else:
                        # Desempaqueta el resultado en root.left, aux, respetando ese mismo orden.
                        root.left, aux = reemplazo(root.left)
                        # Actualiza la clave o valor del nodo con la clave o valor del nodo de aux.
                        root.value = aux.value
                        # Actualiza los datos adicionales asociados a la clave del nodo con los datos
                        # adicionales asociados a la clave del nodo de aux.
                        root.other_values = aux.other_values   # <- la línea que faltaba
                # Guarda en root el resultado de self.auto_balance con los argumentos indicados.
                root = self.auto_balance(root)
                # Recalcula la altura porque los enlaces del subárbol pudieron cambiar.
                self.update_height(root)
            # Devuelve juntos, en este orden: root, x, otros.
            return root, x, otros

        # Desempaqueta el resultado en self.root, x, otros, respetando ese mismo orden.
        self.root, x, otros = eliminar(self.root, value)
        # Devuelve juntos, en este orden: x, otros.
        return x, otros
