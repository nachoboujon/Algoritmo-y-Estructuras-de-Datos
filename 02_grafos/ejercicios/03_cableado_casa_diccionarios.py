# EJERCICIO
# Cablear una casa usando un grafo de diccionarios
#
# PARA QUÉ SIRVE
# Resolver dos problemas: cuánto cable se necesita para conectar todos los ambientes y cuál es la
# ruta más corta entre dos de ellos.
#
# DATOS QUE USA
# Los ambientes son puntos de la red. Cada conexión indica dos ambientes y una distancia en
# metros.
#
# IDEA PARA ENTENDERLO
# Kruskal selecciona conexiones para unir toda la casa. Dijkstra calcula distancias desde
# habitación 1 y recuerda por dónde se llegó a cada lugar.
#
# QUÉ VAS A VER
# Se imprime el cableado elegido, el total de metros y la ruta desde habitación 1 a sala de estar.
#
# EJEMPLO PARA SEGUIRLO
# Los diccionarios representan puntos y conexiones. Esta versión usa distancias distintas de la
# otra versión de casa; no deben dar necesariamente los mismos números.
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

grafo_casa = Graph(dirigido=False)

# PASO 1. Cada nombre será un punto de la red de la casa.
ambientes = ["cocina", "comedor", "cochera", "quincho", "baño 1", "baño 2",
             "habitación 1", "habitación 2", "sala de estar", "terraza", "patio"]

for ambiente in ambientes:
    grafo_casa.insert_vertice(ambiente)

# Cada conexión indica dónde podría pasar un cable y cuántos metros requeriría. Este enlace entre
# cocina y comedor mide 5.
grafo_casa.insert_arista("cocina", "comedor", 5)
grafo_casa.insert_arista("cocina", "baño 1", 8)
grafo_casa.insert_arista("cocina", "habitación 1", 12)
grafo_casa.insert_arista("comedor", "sala de estar", 7)
grafo_casa.insert_arista("comedor", "baño 1", 4)
grafo_casa.insert_arista("comedor", "quincho", 10)
grafo_casa.insert_arista("cochera", "patio", 6)
grafo_casa.insert_arista("cochera", "quincho", 9)
grafo_casa.insert_arista("cochera", "habitación 2", 15)
grafo_casa.insert_arista("quincho", "terraza", 11)
grafo_casa.insert_arista("quincho", "baño 2", 7)
grafo_casa.insert_arista("baño 1", "baño 2", 3)
grafo_casa.insert_arista("baño 2", "habitación 2", 5)
grafo_casa.insert_arista("habitación 1", "habitación 2", 6)
grafo_casa.insert_arista("habitación 2", "sala de estar", 8)
grafo_casa.insert_arista("terraza", "patio", 10)
grafo_casa.insert_arista("sala de estar", "terraza", 4)

grafo_casa.insert_arista("cocina", "terraza", 15)
grafo_casa.insert_arista("cochera", "baño 1", 10)
grafo_casa.insert_arista("cochera", "sala de estar", 14)
grafo_casa.insert_arista("quincho", "habitación 1", 13)

# PASO 2. Elegimos las conexiones necesarias para unir todos los ambientes con el menor total de
# cable. No se trata todavía de una ruta entre dos habitaciones.
arbol_expansion_minima = grafo_casa.kruskal("cocina")

# La respuesta de Kruskal está escrita como texto. Separamos las conexiones, extraemos sus metros y
# los sumamos.
total_metros_cable = 0
for arbol in arbol_expansion_minima:
    segmentos = arbol.split(';')
    for segmento in segmentos:
        partes = segmento.split('-')
        if len(partes) == 3:
            distancia = int(partes[2])
            total_metros_cable += distancia

print("Árbol de expansión mínima:", arbol_expansion_minima)
print("Metros de cable necesarios para conectar todos los ambientes:", total_metros_cable)

# PASO 3. Ahora hacemos otra pregunta: ¿cuánto cuesta llegar desde habitación 1 a cada ambiente?
# Dijkstra devuelve también desde dónde se llegó a cada uno.
camino_minimo = grafo_casa.dijkstra("habitación 1")

distancia_sala_estar = 0
ruta = []
while not camino_minimo.is_empty():
    nodo = camino_minimo.pop()
    # Encontramos el registro del destino. Su posición [0] guarda la distancia; dentro de [1] están
    # el nombre, el nodo y el lugar anterior de la ruta.
    if nodo[1][0] == "sala de estar":
        distancia_sala_estar = nodo[0]
        while nodo:
            # Reconstruimos desde la sala hacia el origen. Como avanzamos al revés, colocamos cada
            # nombre al principio de ruta para que quede en orden de salida a llegada.
            ruta.insert(0, nodo[1][0])
            # Buscamos el registro del ambiente anterior. next devuelve ese primer registro o None
            # cuando ya llegamos al comienzo.
            nodo = next((n for n in camino_minimo.get_elements() if n[1][0] == nodo[1][2]), None)
        break

print("Ruta más corta desde 'habitación 1' a 'sala de estar':", " -> ".join(ruta))
print("Metros de cable de red necesarios:", distancia_sala_estar)
