# EJERCICIO
# Conectar cinco puntos con el menor costo
#
# PARA QUÉ SIRVE
# Construir una red de cinco puntos y elegir conexiones que los unan gastando lo menos posible.
#
# DATOS QUE USA
# R, F, X, Z y T son los puntos. Cada conexión tiene un número que representa su costo.
#
# IDEA PARA ENTENDERLO
# Un grafo es una red de puntos y conexiones. Kruskal revisa primero las conexiones más baratas y
# evita formar vueltas cerradas.
#
# QUÉ VAS A VER
# Se imprime la red y después las conexiones elegidas. Las llamadas de otros recorridos que
# estaban desactivadas no forman parte de la ejecución.
#
# EJEMPLO PARA SEGUIRLO
# No se busca sólo ir de un punto a otro: se busca conectar todos los puntos con el menor costo
# total.
#

# NOMBRES QUE APARECEN EN EL CÓDIGO
# vértice: un punto de la red; arista: una conexión. En inglés aparecen como vertex y edge.
# origin/origen es desde dónde salimos; destination/destino es a dónde queremos llegar.
# weight/peso es el costo de una conexión; el costo de una ruta suma todas las que atraviesa.
#

# PREPARACIÓN. Estas líneas permiten encontrar las clases auxiliares de este tema. No resuelven el
# ejercicio; el trabajo con los datos empieza después de los imports.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))
_sistema.path.insert(0, str(_carpeta_tema / "datos"))

from grafo_diccionarios import Graph

# PASO 1. Estos nombres son puntos de una red de ejemplo, no letras con un significado especial para
# el algoritmo.
letras = ['R', 'F', 'X', 'Z', 'T']

grafo = Graph(dirigido=False)
for letra in letras:
    # Este diccionario de ejemplo no se usa después: la inserción efectiva se hace con
    # insert_vertice(letra).
    nodo = {
        'value': letra,
        'aristas': [],
        }
    grafo.insert_vertice(letra)

# PASO 2. Conectamos dos puntos y damos un costo al enlace. Por ejemplo, ir entre X y Z por esta
# conexión cuesta 9.
grafo.insert_arista('X', 'Z', 9)
grafo.insert_arista('X', 'R', 5)
grafo.insert_arista('F', 'X', 2)
grafo.insert_arista('F', 'R', 2)
grafo.insert_arista('T', 'R', 8)
grafo.insert_arista('T', 'F', 3)
grafo.insert_arista('T', 'X', 6)
grafo.insert_arista('Z', 'R', 4)

grafo.show_graph()

# PASO 3. Elegimos conexiones que alcancen todos los puntos con el menor costo total y sin formar
# ciclos.
arbol_expansion = grafo.kruskal('T')
print(arbol_expansion)
# La estructura devuelve texto con conexiones separadas por ;. Lo dividimos para mostrar cada enlace
# por separado. Aquí se lee el primer componente del resultado.
for arista in arbol_expansion[0].split(';'):
    origen, destino, peso = arista.split('-')
    print(f"origen: {origen} -> destino: {destino} peso: {peso}")
