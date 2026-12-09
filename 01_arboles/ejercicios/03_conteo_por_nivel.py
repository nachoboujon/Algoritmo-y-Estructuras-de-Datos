# EJERCICIO
# Cuántos nodos hay en un nivel
#
# PARA QUÉ SIRVE
# Contar las casillas que hay a una distancia determinada de la raíz, que es la casilla de arriba
# del árbol.
#
# DATOS QUE USA
# Se cargan 10, 5, 15, 3, 7, 12 y 18. La raíz está en el nivel 0; sus hijos están en el nivel 1.
#
# IDEA PARA ENTENDERLO
# La función baja por ambas ramas. Cuando llega al nivel pedido suma 1 por cada nodo que existe
# allí.
#
# QUÉ VAS A VER
# El ejemplo pide el nivel 6: como el árbol sólo llega al nivel 2, encuentra 0 nodos. Para
# completar el nivel 6 harían falta 64.
#
# EJEMPLO PARA SEGUIRLO
# Para verlo más fácil, cambiá nivel_a_consultar a 1: debería encontrar los nodos 5 y 15, y no
# faltaría ninguno.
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

tree = BinaryTree()

# Recibe el árbol y un nivel (raíz = 0). Devuelve una cantidad: por ejemplo, en el árbol cargado el
# nivel 1 tiene 2 nodos.
def contar_nodos_en_nivel(arbol, nivel):
    # Ayudante del conteo: root es el lugar actual, nivel_actual dice a qué nivel llegamos y
    # nivel_buscado dice dónde debemos contar.
    def __contar_nodos(root, nivel_actual, nivel_buscado):
        # Si aquí no hay nodo, esta rama no aporta nada al conteo. Devolvemos 0 y dejamos de bajar
        # por ella.
        if root is None:
            return 0
        # Llegamos a la altura que nos interesa. Este nodo sí cuenta, por eso devuelve 1; ya no hace
        # falta revisar sus hijos.
        if nivel_actual == nivel_buscado:
            return 1
        else:
            # Todavía estamos por encima del nivel pedido: contamos por la izquierda y por la
            # derecha, y sumamos ambas respuestas. Bajar a un hijo aumenta el nivel en 1.
            return __contar_nodos(root.left, nivel_actual + 1, nivel_buscado) + \
                   __contar_nodos(root.right, nivel_actual + 1, nivel_buscado)

    # La primera revisión empieza en la raíz. Su nivel es 0.
    return __contar_nodos(arbol.root, 0, nivel)

# Compara la cantidad encontrada con la máxima posible. Devuelve dos datos: si el nivel está
# completo y cuántos nodos le faltan.
def analizar_nivel(arbol, nivel):
    nodos_en_nivel = contar_nodos_en_nivel(arbol, nivel)
    # Cada nodo puede tener dos hijos. Por eso los máximos por nivel son 1, 2, 4, 8...; 2 ** nivel
    # calcula ese máximo.
    nodos_necesarios = 2 ** nivel

    nivel_completo = nodos_en_nivel == nodos_necesarios
    # Restamos lo que realmente hay de lo que podría haber. Ese es el número de lugares vacíos del
    # nivel.
    nodos_faltantes = nodos_necesarios - nodos_en_nivel

    return nivel_completo, nodos_faltantes

arbol = BinaryTree()
# DATOS DEL EJEMPLO. 10 queda en la raíz; 5 y 15 en nivel 1; 3, 7, 12 y 18 en nivel 2.
arbol.insert_node(10)
arbol.insert_node(5)
arbol.insert_node(15)
arbol.insert_node(3)
arbol.insert_node(7)
arbol.insert_node(12)
arbol.insert_node(18)

# CAMBIÁ ESTE VALOR PARA PRACTICAR. Con 1 deberías obtener 2 nodos; con 2, 4 nodos; con 6, ninguno.
nivel_a_consultar = 6
nodos_en_nivel = contar_nodos_en_nivel(arbol, nivel_a_consultar)
nivel_completo, nodos_faltantes = analizar_nivel(arbol, nivel_a_consultar)

print(f"Nodos en el nivel {nivel_a_consultar}: {nodos_en_nivel}")
print(f"¿El nivel {nivel_a_consultar} está completo? {'Sí' if nivel_completo else 'No'}")
print(f"Nodos faltantes para completar el nivel {nivel_a_consultar}: {nodos_faltantes}")
