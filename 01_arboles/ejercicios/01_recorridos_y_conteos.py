# EJERCICIO
# Recorridos y conteos de números
#
# PARA QUÉ SIRVE
# Guardar números en un árbol y aprender a consultarlos en distintos órdenes.
#
# DATOS QUE USA
# Se generan 1000 enteros entre 1 y 10000. Pueden aparecer números repetidos.
#
# IDEA PARA ENTENDERLO
# El árbol guarda cada número en un nodo, es decir, una casilla conectada con hasta dos hijos. Los
# menores van a la izquierda y los mayores o iguales a la derecha.
#
# QUÉ VAS A VER
# Al final se muestran recorridos, búsquedas, alturas y cuántos números son pares o impares. Los
# valores cambian cada vez que ejecutás el programa.
#
# EJEMPLO PARA SEGUIRLO
# Para seguirlo a mano, imaginá que se insertan 10, 5 y 15: 10 queda arriba, 5 a su izquierda y 15
# a su derecha.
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

import random
from arbol_binario import BinaryTree

# PASO 1. Creamos el lugar donde se guardarán los números. Todavía no contiene ninguno.
tree = BinaryTree()
# Agregamos 1000 números. No usamos el número de vuelta: por eso se escribe _.
for _ in range(1000):
    random_value = random.randint(1, 10000)
    tree.insert_node(random_value)

print("Pre-order Traversal:")
# PASO 2. Cambiamos el orden de lectura, no los datos guardados. Preorden muestra primero la raíz;
# inorden los muestra de menor a mayor.
tree.preorden()
print("\nIn-order Traversal:")
tree.inorden()
print("\nPost-order Traversal:")
tree.postorden()
print("\nLevel-order Traversal:")
tree.by_level()

# PASO 3. Elegimos un número y preguntamos si está guardado. Como es aleatorio, puede no existir.
number_to_search = random.randint(1, 10000)
found_node = tree.search(number_to_search)
print(f"\nSearching for {number_to_search}: {'Found' if found_node else 'Not found'}")

# Intentamos borrar tres números. Que se elijan al azar no garantiza que estén en el árbol.
for _ in range(3):
    number_to_delete = random.randint(1, 10000)
    delete_result = tree.delete_node(number_to_delete)
    print(f"Deleting {number_to_delete}: {'Deleted' if delete_result else 'Not found in tree'}")

# PASO 4. Medimos por separado la rama izquierda y la derecha para ver cuánto creció cada lado.
left_height = tree.left_height()
right_height = tree.right_height()
print(f"\nAltura del subárbol izquierdo: {left_height}")
print(f"Altura del subárbol derecho: {right_height}")

element_to_count = random.randint(1, 10000)
# OJO: search devuelve un nodo o None. A pesar del nombre occurrences, esta línea no cuenta
# repeticiones.
occurrences = tree.search(element_to_count)
print(f"numero de ocurrencias del elemento {element_to_count}: {occurrences}")

even_count = 0
odd_count = 0

# Recibe un nodo y revisa todos los números que cuelgan de él. No devuelve cantidades: aumenta
# even_count (pares) y odd_count (impares).
def count_even_odd(node):
    # Todas las llamadas usan los mismos contadores: así lo contado en una rama se suma a lo contado
    # en la otra.
    global even_count, odd_count
    if node is not None:
        # El resto de dividir por 2 permite distinguir pares: si es cero, el número es par.
        if node.value % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
        # Después del número actual, seguimos con sus dos ramas. La función se llama a sí misma para
        # repetir la revisión.
        count_even_odd(node.left)
        count_even_odd(node.right)

count_even_odd(tree.root)
print(f"Números pares: {even_count}")
print(f"Números impares: {odd_count}")
