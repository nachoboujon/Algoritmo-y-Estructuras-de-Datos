# EJERCICIO
# Nodos, hojas, padre y altura
#
# PARA QUÉ SIRVE
# Obtener cinco datos de un árbol: cantidad de nodos, cantidad de hojas, sus valores, el padre de
# un nodo y la altura.
#
# DATOS QUE USA
# El árbol de ejemplo contiene 10, 5, 15, 3, 7, 12 y 18.
#
# IDEA PARA ENTENDERLO
# Se guardan los nodos que faltan revisar en una lista. Se saca el último y se agregan sus hijos:
# así se termina visitando todo el árbol.
#
# QUÉ VAS A VER
# Hay 7 nodos y 4 hojas (3, 7, 12 y 18). El padre de 7 es 5. La altura es 3 porque este ejercicio
# cuenta la raíz como el primer escalón.
#
# EJEMPLO PARA SEGUIRLO
# Una hoja es un nodo sin hijos. El padre es el nodo que apunta directamente a otro.
#

# NOMBRES QUE APARECEN EN EL CÓDIGO
# root: nodo desde el que estamos trabajando; left: su hijo izquierdo; right: su hijo derecho.
# value: el valor usado para ordenar; other_value u other_values: su ficha con más información.
# Cuando una función se llama a sí misma con un hijo, repite la misma tarea en esa rama menor.
#

# PREPARACIÓN. Estas líneas permiten encontrar las clases auxiliares de este tema. No resuelven el
# ejercicio; el trabajo con los datos empieza después de los imports.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from arbol_binario import BinaryTree

arbol = BinaryTree()
arbol.insert_node(10)
arbol.insert_node(5)
arbol.insert_node(15)
arbol.insert_node(3)
arbol.insert_node(7)
arbol.insert_node(12)
arbol.insert_node(18)

# PARTE A. Contamos cada nodo una sola vez. pendientes_nodos guarda los lugares que todavía falta
# revisar.
total_nodos = 0
pendientes_nodos = [arbol.root]

while pendientes_nodos:
    # Sacamos un pendiente para revisarlo. Sus hijos se agregan a la lista para que también sean
    # revisados.
    nodo_actual = pendientes_nodos.pop()
    if nodo_actual is not None:
        total_nodos += 1
        pendientes_nodos.append(nodo_actual.left)
        pendientes_nodos.append(nodo_actual.right)

print(f"Número total de nodos en el árbol: {total_nodos}")

# PARTE B. Ahora contamos sólo las hojas, es decir, los nodos que no tienen hijos.
total_hojas = 0
pendientes_hojas = [arbol.root]

while pendientes_hojas:
    nodo_actual = pendientes_hojas.pop()
    if nodo_actual is not None:
        # Se cumplen las dos condiciones a la vez: no hay hijo izquierdo ni derecho. Por eso este
        # nodo es una hoja.
        if nodo_actual.left is None and nodo_actual.right is None:
            total_hojas += 1
        pendientes_hojas.append(nodo_actual.left)
        pendientes_hojas.append(nodo_actual.right)

print(f"Número total de hojas en el árbol: {total_hojas}")

print("Información de los nodos hojas:")
# PARTE C. Repetimos el recorrido, pero esta vez mostramos el valor de cada hoja en lugar de sólo
# contarla.
pendientes_mostrar_hojas = [arbol.root]

while pendientes_mostrar_hojas:
    nodo_actual = pendientes_mostrar_hojas.pop()
    if nodo_actual is not None:
        if nodo_actual.left is None and nodo_actual.right is None:
            print(f"Hoja: {nodo_actual.value}")
        pendientes_mostrar_hojas.append(nodo_actual.left)
        pendientes_mostrar_hojas.append(nodo_actual.right)

# PARTE D. Buscamos quién es el padre de 7. Cada pendiente guarda (nodo, padre) para no perder esa
# relación al avanzar.
valor_a_buscar = 7
padre = None
pendientes_padre = [(arbol.root, None)]

while pendientes_padre:
    nodo_actual, padre_actual = pendientes_padre.pop()
    if nodo_actual is not None:
        if nodo_actual.value == valor_a_buscar:
            # Encontramos el valor pedido: conservamos su padre y terminamos la búsqueda.
            padre = padre_actual
            break
        pendientes_padre.append((nodo_actual.left, nodo_actual))
        pendientes_padre.append((nodo_actual.right, nodo_actual))

if padre:
    print(f"El padre del nodo {valor_a_buscar} es: {padre.value}")
else:
    print(f"El nodo {valor_a_buscar} no tiene padre o no existe.")

# PARTE E. Guardamos la profundidad más grande que encontremos. En este archivo la raíz cuenta como
# 1, por lo que el ejemplo mide 3.
altura_arbol = 0
if arbol.root is not None:
    pendientes_altura = [(arbol.root, 1)]

    while pendientes_altura:
        nodo_actual, altura_actual = pendientes_altura.pop()
        if nodo_actual is not None:
            # Comparamos el nivel del nodo actual con el mayor registrado. Nos quedamos con el más
            # alto, aunque después recorramos una rama más corta.
            altura_arbol = max(altura_arbol, altura_actual)
            pendientes_altura.append((nodo_actual.left, altura_actual + 1))
            pendientes_altura.append((nodo_actual.right, altura_actual + 1))

print(f"La altura del árbol es: {altura_arbol}")
