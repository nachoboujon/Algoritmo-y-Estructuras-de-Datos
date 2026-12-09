# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/graph_ejercicio_14.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Calcula el cableado de una casa usando un grafo ponderado.
# Origen: graph_ejercicio_14.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga contextlib para utilizar sus funciones en este archivo.
# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))
_sistema.path.insert(0, str(_carpeta_tema / "datos"))

import contextlib
# Carga io para utilizar sus funciones en este archivo.
import io
# Carga inf desde math para reutilizar sus operaciones.
from math import inf

# graph.py ejecuta código de prueba cuando se importa (imprime cosas), por eso se silencia
with contextlib.redirect_stdout(io.StringIO()):
    # Carga Graph desde graph para reutilizar sus operaciones.
    from grafo_objetos import Graph
# Carga HeapMin desde heap para reutilizar sus operaciones.
from heap_prioridades import HeapMin

# ---------------------------------------------------------------
# a. Ambientes de la casa (vértices)
# ---------------------------------------------------------------
# Guarda en ambientes una lista con los datos iniciales de este bloque.
ambientes = [
    'cocina', 'comedor', 'cochera', 'quincho', 'baño 1', 'baño 2',
    'habitación 1', 'habitación 2', 'sala de estar', 'terraza', 'patio',
]

# b. (ambiente 1, ambiente 2, distancia en metros)
# Todos los ambientes tienen al menos 3 conexiones; la sala de estar y el patio tienen 5.
# Guarda en conexiones una lista con los datos iniciales de este bloque.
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


# ---------------------------------------------------------------
# Grafo no dirigido
# ---------------------------------------------------------------
# Guarda en casa un grafo nuevo con el sentido de conexiones indicado.
casa = Graph(is_dir=False)

# Recorre ambientes; en cada vuelta guarda el elemento en ambiente.
# Recorre ambientes; en cada vuelta ambiente recibe el elemento correspondiente.
for ambiente in ambientes:
    casa.add_vertex(ambiente)

# Recorre conexiones; en cada vuelta guarda el elemento en (ambiente1, ambiente2, metros).
# Recorre conexiones; en cada vuelta (ambiente1, ambiente2, metros) recibe el elemento correspondiente.
for ambiente1, ambiente2, metros in conexiones:
    casa.add_edge(metros, ambiente1, ambiente2)


# ---------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------
# Calcula un camino de costo mínimo y reconstruye la secuencia mediante predecesores.
# Parámetro origen: nombre del vértice de partida.
# Parámetro destino: nombre del vértice de llegada.
def camino_mas_corto(casa, origen, destino):
    # Registra el mejor costo conocido para llegar a cada vértice.
    # Guarda en distancia un diccionario vacío para acumular claves y valores.
    distancia = {}
    # Registra el predecesor de cada vértice para reconstruir la ruta.
    # Guarda en anterior un diccionario vacío para acumular claves y valores.
    anterior = {}
    # Recorre casa; en cada vuelta guarda el elemento en vertice.
    # Recorre casa; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in casa:
        # Actualiza distancia[vertice.value] con inf.
        distancia[vertice.value] = inf
        # Actualiza anterior[vertice.value] con None, que indica ausencia de dato o de nodo.
        anterior[vertice.value] = None
    # Actualiza distancia[origen] con 0.
    distancia[origen] = 0

    # Guarda en pendientes una cola de prioridad mínima, inicialmente vacía.
    pendientes = HeapMin()                        # el heap entrega siempre el de menor distancia
    # Incorpora el dato a pendientes; se atiende según el orden o la prioridad de esa estructura.
    pendientes.arrive(origen, 0)
    # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
    # Sigue procesando mientras queden nodos pendientes en la estructura auxiliar.
    while pendientes.size() > 0:
        # Desempaqueta el resultado en costo, actual, respetando ese mismo orden.
        costo, actual = pendientes.attention()    # el heap devuelve [distancia, ambiente]
        # Ejecuta esta rama cuando se cumple: costo == distancia[actual].
        if costo == distancia[actual]:            # si el costo es viejo (ya se mejoró) se ignora
            # Guarda en posicion el resultado de buscar en casa; comprobá si existe antes de usarlo.
            posicion = casa.search(actual, 'value')
            # Revisa las aristas que salen del vértice actual.
            # Recorre casa[posicion].edges; en cada vuelta conexion recibe el elemento correspondiente.
            for conexion in casa[posicion].edges:
                # Guarda en nuevo_costo el cálculo costo + conexion.weight.
                nuevo_costo = costo + conexion.weight
                # Si esta ruta mejora la distancia conocida, guarda el costo y el predecesor.
                # Ejecuta esta rama cuando se cumple: nuevo_costo < distancia[conexion.destination].
                if nuevo_costo < distancia[conexion.destination]:
                    # Actualiza distancia[conexion.destination] con nuevo_costo.
                    distancia[conexion.destination] = nuevo_costo
                    # Actualiza anterior[conexion.destination] con actual.
                    anterior[conexion.destination] = actual
                    # Incorpora el dato a pendientes; se atiende según el orden o la prioridad de esa
                    # estructura.
                    pendientes.arrive(conexion.destination, nuevo_costo)

    # Acumula el recorrido desde destino hacia origen; luego se invierte.
    # Guarda en camino una lista vacía.
    camino = []
    # Ejecuta esta rama cuando se cumple: distancia[destino] != inf.
    if distancia[destino] != inf:
        # Guarda en ambiente destino.
        ambiente = destino
        # Repite este bloque mientras se cumpla: ambiente is not None.
        # Repite el bloque mientras se cumpla ambiente is not None.
        while ambiente is not None:               # se arma el camino de atrás para adelante
            # Agrega ambiente al final de camino.
            camino.append(ambiente)
            # Guarda en ambiente el dato de anterior ubicado en la posición o clave ambiente.
            ambiente = anterior[ambiente]
        camino.reverse()
    # Devuelve juntos, en este orden: camino, distancia[destino].
    return camino, distancia[destino]


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
print('--- a y b. Ambientes y sus conexiones (distancia en metros) ---')
# Recorre casa; en cada vuelta guarda el elemento en vertice.
# Recorre casa; en cada vuelta vertice recibe el elemento correspondiente.
for vertice in casa:
    print(vertice.value, '-', len(vertice.edges), 'conexiones:')
    # Revisa las aristas que salen del vértice actual.
    # Recorre vertice.edges; en cada vuelta conexion recibe el elemento correspondiente.
    for conexion in vertice.edges:
        print('    ', conexion.destination, ':', conexion.weight, 'm')

print('\n--- c. Árbol de expansión mínimo ---')
# Guarda en arbol el bosque de expansión mínima calculado con Kruskal.
arbol = casa.kruskal('cocina')           # texto con las aristas: "origen-destino-peso;origen-destino-peso;..."
# Guarda en metros_cable 0.
metros_cable = 0
# Recorre arbol.split(';'); en cada vuelta guarda el elemento en arista.
# Recorre arbol.split(';'); en cada vuelta arista recibe el elemento correspondiente.
for arista in arbol.split(';'):
    # Desempaqueta el resultado en origen, destino, metros, respetando ese mismo orden.
    origen, destino, metros = arista.split('-')
    print(origen, '<->', destino, ':', metros, 'm')
    # Suma int(metros) en metros_cable para acumular el resultado.
    metros_cable += int(metros)
print('Metros de cable necesarios para conectar todos los ambientes:', metros_cable)

print('\n--- d. Camino más corto de habitación 1 a sala de estar ---')
# Desempaqueta el resultado en camino, metros, respetando ese mismo orden.
camino, metros = camino_mas_corto(casa, 'habitación 1', 'sala de estar')
print('Camino:', ' -> '.join(camino))
print('Metros de cable de red entre el router y el Smart TV:', metros)
