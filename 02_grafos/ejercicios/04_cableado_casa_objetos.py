# EJERCICIO
# Cablear una casa usando un grafo de objetos
#
# PARA QUÉ SIRVE
# Elegir cables para conectar toda la casa con el menor total y calcular una ruta corta entre dos
# ambientes.
#
# DATOS QUE USA
# ambientes enumera habitaciones. Cada tupla de conexiones tiene (ambiente inicial, ambiente
# final, metros).
#
# IDEA PARA ENTENDERLO
# Se construye una red y se hacen dos consultas: Kruskal para el cableado completo y Dijkstra para
# la ruta entre habitación 1 y sala de estar.
#
# QUÉ VAS A VER
# Con estos datos, el cableado total elegido mide 45 metros. La ruta pedida mide 7 metros y pasa
# por baño 1.
#
# EJEMPLO PARA SEGUIRLO
# La función camino_mas_corto recuerda dos cosas de cada habitación: el menor costo encontrado y
# desde qué habitación se llegó a ella.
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

import contextlib
import io
from math import inf

with contextlib.redirect_stdout(io.StringIO()):
    from grafo_objetos import Graph
from heap_prioridades import HeapMin

# PASO 1. Cargamos habitaciones y posibles conexiones. Un ambiente es un punto del grafo; una
# conexión es un cable con su longitud.
ambientes = [
    'cocina', 'comedor', 'cochera', 'quincho', 'baño 1', 'baño 2',
    'habitación 1', 'habitación 2', 'sala de estar', 'terraza', 'patio',
]

conexiones = [
    ('cocina', 'comedor', 4), ('cocina', 'sala de estar', 6), ('cocina', 'patio', 5),
    ('cocina', 'cochera', 9),
    ('comedor', 'sala de estar', 5), ('comedor', 'terraza', 7), ('comedor', 'patio', 8),
    ('sala de estar', 'habitación 1', 9), ('sala de estar', 'habitación 2', 8),
    ('sala de estar', 'baño 1', 4),
    ('habitación 1', 'habitación 2', 4), ('habitación 1', 'baño 1', 3), ('habitación 1', 'baño 2', 6),
    ('habitación 2', 'baño 2', 3), ('baño 1', 'baño 2', 4),
    ('cochera', 'patio', 7), ('cochera', 'quincho', 12),
    ('quincho', 'patio', 6), ('quincho', 'terraza', 10),
    ('terraza', 'patio', 4),
]

casa = Graph(is_dir=False)

for ambiente in ambientes:
    casa.add_vertex(ambiente)

for ambiente1, ambiente2, metros in conexiones:
    casa.add_edge(metros, ambiente1, ambiente2)

# Recibe casa, origen y destino. Devuelve (lista de ambientes de la ruta, metros totales). Si no hay
# ruta, devuelve una lista vacía y distancia infinita.
def camino_mas_corto(casa, origen, destino):
    # Para cada habitación guardaremos el menor costo encontrado hasta ahora. No es la distancia de
    # un solo cable, sino la suma de la ruta completa.
    distancia = {}
    # También recordamos desde qué habitación llegamos. Esto permite reconstruir la ruta una vez
    # terminadas las cuentas.
    anterior = {}
    for vertice in casa:
        # Al empezar no conocemos una ruta: usamos infinito para que cualquier ruta real pueda
        # mejorarla.
        distancia[vertice.value] = inf
        anterior[vertice.value] = None
    # Ya estamos en el origen; llegar desde él a sí mismo cuesta cero metros.
    distancia[origen] = 0

    # Atendemos primero la habitación con menor costo propuesto. El heap mínimo permite retirarla
    # antes que las más lejanas.
    pendientes = HeapMin()
    pendientes.arrive(origen, 0)
    while pendientes.size() > 0:
        costo, actual = pendientes.attention()
        # Puede haber propuestas viejas para la misma habitación. Sólo seguimos con la que coincide
        # con el mejor costo que conservamos.
        if costo == distancia[actual]:
            posicion = casa.search(actual, 'value')
            for conexion in casa[posicion].edges:
                # Probamos ir hasta el ambiente actual y desde allí tomar otro cable: sumamos lo
                # recorrido y los metros del cable siguiente.
                nuevo_costo = costo + conexion.weight
                # Esta ruta es más corta que la conocida: cambiamos su costo y recordamos que
                # llegamos desde actual.
                if nuevo_costo < distancia[conexion.destination]:
                    distancia[conexion.destination] = nuevo_costo
                    anterior[conexion.destination] = actual
                    pendientes.arrive(conexion.destination, nuevo_costo)

    camino = []
    if distancia[destino] != inf:
        ambiente = destino
        while ambiente is not None:
            camino.append(ambiente)
            # Seguimos al ambiente anterior, desde el destino hacia el origen. Al terminar
            # invertimos la lista para imprimirla en el sentido del viaje.
            ambiente = anterior[ambiente]
        camino.reverse()
    return camino, distancia[destino]

print('--- a y b. Ambientes y sus conexiones (distancia en metros) ---')
for vertice in casa:
    print(vertice.value, '-', len(vertice.edges), 'conexiones:')
    for conexion in vertice.edges:
        print('    ', conexion.destination, ':', conexion.weight, 'm')

print('\n--- c. Árbol de expansión mínimo ---')
# PASO 2. Esta consulta elige cables para conectar toda la casa. Sumamos sus pesos para saber el
# material necesario: con estos datos da 45 metros.
arbol = casa.kruskal('cocina')
metros_cable = 0
for arista in arbol.split(';'):
    origen, destino, metros = arista.split('-')
    print(origen, '<->', destino, ':', metros, 'm')
    metros_cable += int(metros)
print('Metros de cable necesarios para conectar todos los ambientes:', metros_cable)

print('\n--- d. Camino más corto de habitación 1 a sala de estar ---')
# PASO 3. La ruta de este par de ambientes requiere 7 metros: habitación 1 -> baño 1 -> sala de
# estar.
camino, metros = camino_mas_corto(casa, 'habitación 1', 'sala de estar')
print('Camino:', ' -> '.join(camino))
print('Metros de cable de red entre el router y el Smart TV:', metros)
