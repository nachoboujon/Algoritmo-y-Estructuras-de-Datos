# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/graph_ejercicio_5.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Modela una red informática y calcula recorridos y conexiones mínimas.
# Origen: graph_ejercicio_5.py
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
# Datos de la figura: (nombre del equipo, tipo)
# ---------------------------------------------------------------
# Guarda en equipos una lista con los datos iniciales de este bloque.
equipos = [
    ('Red Hat', 'notebook'), ('Debian', 'notebook'), ('Arch', 'notebook'),
    ('Manjaro', 'pc'), ('Parrot', 'pc'), ('Fedora', 'pc'), ('Ubuntu', 'pc'), ('Mint', 'pc'),
    ('Guaraní', 'servidor'), ('MongoDB', 'servidor'),
    ('Impresora', 'impresora'),
    ('Switch 1', 'switch'), ('Switch 2', 'switch'),
    ('Router 1', 'router'), ('Router 2', 'router'), ('Router 3', 'router'),
]

# (equipo 1, equipo 2, peso de la conexión)
# Guarda en conexiones una lista con los datos iniciales de este bloque.
conexiones = [
    ('Manjaro', 'Switch 2', 40), ('Parrot', 'Switch 2', 12), ('MongoDB', 'Switch 2', 5),
    ('Fedora', 'Switch 2', 3), ('Arch', 'Switch 2', 56), ('Switch 2', 'Router 3', 61),
    ('Router 3', 'Router 2', 50), ('Router 3', 'Router 1', 43), ('Router 2', 'Router 1', 37),
    ('Router 2', 'Guaraní', 9), ('Router 2', 'Red Hat', 25), ('Router 1', 'Switch 1', 29),
    ('Switch 1', 'Debian', 17), ('Switch 1', 'Ubuntu', 18), ('Switch 1', 'Impresora', 22),
    ('Switch 1', 'Mint', 80),
]


# ---------------------------------------------------------------
# a y h. Grafo NO dirigido, cada vértice guarda el nombre y el tipo
# ---------------------------------------------------------------
# Guarda en red un grafo nuevo con el sentido de conexiones indicado.
red = Graph(is_dir=False)

# Recorre equipos; en cada vuelta guarda el elemento en (nombre, tipo).
# Recorre equipos; en cada vuelta (nombre, tipo) recibe el elemento correspondiente.
for nombre, tipo in equipos:
    red.add_vertex(nombre, tipo)

# Recorre conexiones; en cada vuelta guarda el elemento en (equipo1, equipo2, peso).
# Recorre conexiones; en cada vuelta (equipo1, equipo2, peso) recibe el elemento correspondiente.
for equipo1, equipo2, peso in conexiones:
    red.add_edge(peso, equipo1, equipo2)


# ---------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------
# Busca un equipo por nombre y devuelve el tipo guardado en sus datos adicionales.
def tipo_de(red, nombre):
    # Guarda en posicion el resultado de buscar en red; comprobá si existe antes de usarlo.
    posicion = red.search(nombre, 'value')
    # Entrega a quien llamó la función los datos adicionales asociados a la clave del nodo de
    # red[posicion].
    return red[posicion].other_values


# Calcula un camino de costo mínimo y reconstruye la secuencia mediante predecesores.
# Parámetro origen: nombre del vértice de partida.
# Parámetro destino: nombre del vértice de llegada.
def camino_mas_corto(red, origen, destino):

    # Registra el mejor costo conocido para llegar a cada vértice.
    # Guarda en distancia un diccionario vacío para acumular claves y valores.
    distancia = {}
    # Registra el predecesor de cada vértice para reconstruir la ruta.
    # Guarda en anterior un diccionario vacío para acumular claves y valores.
    anterior = {}
    # Recorre red; en cada vuelta guarda el elemento en vertice.
    # Recorre red; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in red:
        # Actualiza distancia[vertice.value] con inf.
        distancia[vertice.value] = inf
        # Actualiza anterior[vertice.value] con None, que indica ausencia de dato o de nodo.
        anterior[vertice.value] = None
    # Actualiza distancia[origen] con 0.
    distancia[origen] = 0

    # Guarda en pendientes una cola de prioridad mínima, inicialmente vacía.
    pendientes = HeapMin()                        # el heap entrega siempre el de menor costo
    # Incorpora el dato a pendientes; se atiende según el orden o la prioridad de esa estructura.
    pendientes.arrive(origen, 0)
    # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
    # Sigue procesando mientras queden nodos pendientes en la estructura auxiliar.
    while pendientes.size() > 0:
        # Desempaqueta el resultado en costo, actual, respetando ese mismo orden.
        costo, actual = pendientes.attention()    # el heap devuelve [costo, equipo]
        # Ejecuta esta rama cuando se cumple: costo == distancia[actual].
        if costo == distancia[actual]:            # si el costo es viejo (ya se mejoró) se ignora
            # Guarda en posicion el resultado de buscar en red; comprobá si existe antes de usarlo.
            posicion = red.search(actual, 'value')
            # Revisa las aristas que salen del vértice actual.
            # Recorre red[posicion].edges; en cada vuelta conexion recibe el elemento correspondiente.
            for conexion in red[posicion].edges:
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
        # Guarda en equipo destino.
        equipo = destino
        # Repite este bloque mientras se cumpla: equipo is not None.
        # Repite el bloque mientras se cumpla equipo is not None.
        while equipo is not None:                 # se arma el camino de atrás para adelante
            # Agrega equipo al final de camino.
            camino.append(equipo)
            # Guarda en equipo el dato de anterior ubicado en la posición o clave equipo.
            equipo = anterior[equipo]
        camino.reverse()
    # Devuelve juntos, en este orden: camino, distancia[destino].
    return camino, distancia[destino]


# Ejecuta recorridos en profundidad y amplitud desde cada notebook indicada.
def resolver_b(red):

    # Recorre ['Red Hat', 'Debian', 'Arch']; en cada vuelta guarda el elemento en notebook.
    # Recorre ['Red Hat', 'Debian', 'Arch']; en cada vuelta notebook recibe el elemento correspondiente.
    for notebook in ['Red Hat', 'Debian', 'Arch']:
        print('\nBarrido en profundidad desde', notebook)
        red.deep_show(notebook)
        print('\nBarrido en amplitud desde', notebook)
        red.amplitude_show(notebook)


# Calcula y muestra el camino de costo mínimo desde los equipos indicados hasta la impresora.
def resolver_c(red):
    # Recorre ['Manjaro', 'Red Hat', 'Fedora']; en cada vuelta guarda el elemento en pc.
    # Recorre ['Manjaro', 'Red Hat', 'Fedora']; en cada vuelta pc recibe el elemento correspondiente.
    for pc in ['Manjaro', 'Red Hat', 'Fedora']:
        # Desempaqueta el resultado en camino, costo, respetando ese mismo orden.
        camino, costo = camino_mas_corto(red, pc, 'Impresora')
        print(pc, ':', ' -> '.join(camino), '| costo:', costo)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
print('--- a. Equipos cargados (nombre -> tipo) ---')
# Recorre red; en cada vuelta guarda el elemento en vertice.
# Recorre red; en cada vuelta vertice recibe el elemento correspondiente.
for vertice in red:
    print(vertice.value, '->', vertice.other_values)

print('\n--- b. Barridos desde los tres notebooks ---')
resolver_b(red)

print('\n--- c. Camino más corto para imprimir ---')
resolver_c(red)

print('\n--- d. Árbol de expansión mínimo ---')
# Guarda en arbol el bosque de expansión mínima calculado con Kruskal.
arbol = red.kruskal('Router 1')          # texto con las aristas: "origen-destino-peso;origen-destino-peso;..."
# Guarda en peso_total 0.
peso_total = 0
# Recorre arbol.split(';'); en cada vuelta guarda el elemento en arista.
# Recorre arbol.split(';'); en cada vuelta arista recibe el elemento correspondiente.
for arista in arbol.split(';'):
    # Desempaqueta el resultado en origen, destino, peso, respetando ese mismo orden.
    origen, destino, peso = arista.split('-')
    print(origen, '<->', destino, '| peso:', peso)
    # Suma int(peso) en peso_total para acumular el resultado.
    peso_total += int(peso)
print('Peso total:', peso_total)

print('\n--- e. PC (no notebook) con el camino más corto al servidor Guaraní ---')
# Inicializa pcs como lista vacía para acumular elementos.
# Guarda en pcs una lista vacía.
pcs = []
# Recorre red; en cada vuelta guarda el elemento en vertice.
# Recorre red; en cada vuelta vertice recibe el elemento correspondiente.
for vertice in red:
    # Ejecuta esta rama cuando se cumple: vertice.other_values == 'pc'.
    if vertice.other_values == 'pc':
        # Agrega vertice.value al final de pcs.
        pcs.append(vertice.value)
# Guarda en mejor_pc None, que indica ausencia de dato o de nodo.
mejor_pc = None
# Guarda en mejor_camino None, que indica ausencia de dato o de nodo.
mejor_camino = None
# Guarda en mejor_costo None, que indica ausencia de dato o de nodo.
mejor_costo = None
# Recorre pcs; en cada vuelta guarda el elemento en pc.
# Recorre pcs; en cada vuelta pc recibe el elemento correspondiente.
for pc in pcs:
    # Desempaqueta el resultado en camino, costo, respetando ese mismo orden.
    camino, costo = camino_mas_corto(red, pc, 'Guaraní')
    # Ejecuta esta rama cuando se cumple: mejor_costo is None or costo < mejor_costo.
    if mejor_costo is None or costo < mejor_costo:
        # Guarda en mejor_pc pc.
        mejor_pc = pc
        # Guarda en mejor_camino camino.
        mejor_camino = camino
        # Guarda en mejor_costo costo.
        mejor_costo = costo
print(mejor_pc, ':', ' -> '.join(mejor_camino), '| costo:', mejor_costo)

print('\n--- f. Computadora del Switch 1 con el camino más corto al servidor MongoDB ---')
# Guarda en pos_switch el resultado de buscar en red; comprobá si existe antes de usarlo.
pos_switch = red.search('Switch 1', 'value')
# Guarda en mejor_equipo None, que indica ausencia de dato o de nodo.
mejor_equipo = None
# Guarda en mejor_camino None, que indica ausencia de dato o de nodo.
mejor_camino = None
# Guarda en mejor_costo None, que indica ausencia de dato o de nodo.
mejor_costo = None
# Revisa las aristas que salen del vértice actual.
# Recorre red[pos_switch].edges; en cada vuelta conexion recibe el elemento correspondiente.
for conexion in red[pos_switch].edges:
    # Guarda en equipo conexion.destination de conexion.
    equipo = conexion.destination
    # Ejecuta esta rama cuando se cumple: tipo_de(red, equipo) in ['pc', 'notebook'].
    if tipo_de(red, equipo) in ['pc', 'notebook']:        # se descartan la impresora y el router
        # Desempaqueta el resultado en camino, costo, respetando ese mismo orden.
        camino, costo = camino_mas_corto(red, equipo, 'MongoDB')
        # Ejecuta esta rama cuando se cumple: mejor_costo is None or costo < mejor_costo.
        if mejor_costo is None or costo < mejor_costo:
            # Guarda en mejor_equipo equipo.
            mejor_equipo = equipo
            # Guarda en mejor_camino camino.
            mejor_camino = camino
            # Guarda en mejor_costo costo.
            mejor_costo = costo
print(mejor_equipo, ':', ' -> '.join(mejor_camino), '| costo:', mejor_costo)

print('\n--- g. La impresora pasa al Router 2: se resuelve de nuevo ---')
red.delete_edge('Switch 1', 'Impresora')
red.add_edge(22, 'Router 2', 'Impresora')
print('\nPunto b:')
resolver_b(red)
print('\nPunto c:')
resolver_c(red)
