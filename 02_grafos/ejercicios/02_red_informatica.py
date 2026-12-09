# EJERCICIO
# Rutas entre equipos de una red
#
# PARA QUÉ SIRVE
# Representar computadoras, servidores y una impresora para saber cómo llegar entre ellos y qué
# conexiones convienen.
#
# DATOS QUE USA
# equipos contiene nombre y tipo de equipo. conexiones contiene (equipo inicial, equipo final,
# costo). Los switches y routers son puntos intermedios de conexión.
#
# IDEA PARA ENTENDERLO
# La red es un grafo: cada equipo es un punto y cada cable es una conexión. Los costos se suman
# cuando una ruta pasa por varios cables.
#
# QUÉ VAS A VER
# Se muestran recorridos, rutas a la impresora, conexiones mínimas y la computadora mejor ubicada
# para llegar a un servidor. Después se mueve la impresora y se repiten consultas.
#
# EJEMPLO PARA SEGUIRLO
# Dijkstra calcula una ruta de menor costo. Kruskal elige cables para conectar toda la red con
# menor costo total: son preguntas diferentes.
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

# PASO 1. Cada pareja indica un equipo y su función en la red. El tipo permite distinguir una PC de
# un router o una impresora.
equipos = [
    ('Red Hat', 'notebook'), ('Debian', 'notebook'), ('Arch', 'notebook'),
    ('Manjaro', 'pc'), ('Parrot', 'pc'), ('Fedora', 'pc'), ('Ubuntu', 'pc'), ('Mint', 'pc'),
    ('Guaraní', 'servidor'), ('MongoDB', 'servidor'),
    ('Impresora', 'impresora'),
    ('Switch 1', 'switch'), ('Switch 2', 'switch'),
    ('Router 1', 'router'), ('Router 2', 'router'), ('Router 3', 'router'),
]

# Cada cable se describe por sus dos extremos y un costo. Los recorridos suman esos costos; no
# cuentan sólo cuántos equipos atraviesan.
conexiones = [
    ('Manjaro', 'Switch 2', 40), ('Parrot', 'Switch 2', 12), ('MongoDB', 'Switch 2', 5),
    ('Fedora', 'Switch 2', 3), ('Arch', 'Switch 2', 56), ('Switch 2', 'Router 3', 61),
    ('Router 3', 'Router 2', 50), ('Router 3', 'Router 1', 43), ('Router 2', 'Router 1', 37),
    ('Router 2', 'Guaraní', 9), ('Router 2', 'Red Hat', 25), ('Router 1', 'Switch 1', 29),
    ('Switch 1', 'Debian', 17), ('Switch 1', 'Ubuntu', 18), ('Switch 1', 'Impresora', 22),
    ('Switch 1', 'Mint', 80),
]

# La conexión sirve en ambos sentidos: si se puede ir del equipo A al B, también se puede volver por
# ese cable.
red = Graph(is_dir=False)

for nombre, tipo in equipos:
    red.add_vertex(nombre, tipo)

for equipo1, equipo2, peso in conexiones:
    red.add_edge(peso, equipo1, equipo2)

# Recibe el nombre de un equipo y devuelve su función en la red, por ejemplo pc, notebook o router.
def tipo_de(red, nombre):
    posicion = red.search(nombre, 'value')
    return red[posicion].other_values

# Recibe red, origen y destino. Devuelve (lista de equipos de la ruta, costo total). Si no hay ruta,
# la lista queda vacía y el costo es infinito.
def camino_mas_corto(red, origen, destino):

    distancia = {}
    anterior = {}
    for vertice in red:
        distancia[vertice.value] = inf
        anterior[vertice.value] = None
    distancia[origen] = 0

    pendientes = HeapMin()
    pendientes.arrive(origen, 0)
    while pendientes.size() > 0:
        costo, actual = pendientes.attention()
        if costo == distancia[actual]:
            posicion = red.search(actual, 'value')
            for conexion in red[posicion].edges:
                nuevo_costo = costo + conexion.weight
                if nuevo_costo < distancia[conexion.destination]:
                    distancia[conexion.destination] = nuevo_costo
                    anterior[conexion.destination] = actual
                    pendientes.arrive(conexion.destination, nuevo_costo)

    camino = []
    if distancia[destino] != inf:
        equipo = destino
        while equipo is not None:
            camino.append(equipo)
            equipo = anterior[equipo]
        camino.reverse()
    return camino, distancia[destino]

# Muestra dos maneras de recorrer la red desde cada notebook: profundidad sigue una rama; amplitud
# visita primero los vecinos cercanos.
def resolver_b(red):

    for notebook in ['Red Hat', 'Debian', 'Arch']:
        print('\nBarrido en profundidad desde', notebook)
        red.deep_show(notebook)
        print('\nBarrido en amplitud desde', notebook)
        red.amplitude_show(notebook)

# Calcula y muestra la ruta más barata desde los equipos indicados hasta la impresora, junto con su
# costo.
def resolver_c(red):
    for pc in ['Manjaro', 'Red Hat', 'Fedora']:
        camino, costo = camino_mas_corto(red, pc, 'Impresora')
        print(pc, ':', ' -> '.join(camino), '| costo:', costo)

print('--- a. Equipos cargados (nombre -> tipo) ---')
for vertice in red:
    print(vertice.value, '->', vertice.other_values)

print('\n--- b. Barridos desde los tres notebooks ---')
resolver_b(red)

print('\n--- c. Camino más corto para imprimir ---')
resolver_c(red)

print('\n--- d. Árbol de expansión mínimo ---')
arbol = red.kruskal('Router 1')
peso_total = 0
for arista in arbol.split(';'):
    origen, destino, peso = arista.split('-')
    print(origen, '<->', destino, '| peso:', peso)
    peso_total += int(peso)
print('Peso total:', peso_total)

print('\n--- e. PC (no notebook) con el camino más corto al servidor Guaraní ---')
# CONSULTA E. Primero reunimos sólo las PC; no incluimos notebooks. Luego comparamos cuánto cuesta
# llegar desde cada una al servidor Guaraní.
pcs = []
for vertice in red:
    if vertice.other_values == 'pc':
        pcs.append(vertice.value)
mejor_pc = None
mejor_camino = None
mejor_costo = None
for pc in pcs:
    camino, costo = camino_mas_corto(red, pc, 'Guaraní')
    # Si es la primera opción o mejora la anterior, guardamos juntos equipo, camino y costo. Al
    # terminar el ciclo, esos tres datos describen la mejor opción.
    if mejor_costo is None or costo < mejor_costo:
        mejor_pc = pc
        mejor_camino = camino
        mejor_costo = costo
print(mejor_pc, ':', ' -> '.join(mejor_camino), '| costo:', mejor_costo)

print('\n--- f. Computadora del Switch 1 con el camino más corto al servidor MongoDB ---')
# CONSULTA F. Sólo comparamos computadoras que estén conectadas directamente a Switch 1. Excluimos
# el router y la impresora.
pos_switch = red.search('Switch 1', 'value')
mejor_equipo = None
mejor_camino = None
mejor_costo = None
for conexion in red[pos_switch].edges:
    equipo = conexion.destination
    if tipo_de(red, equipo) in ['pc', 'notebook']:
        camino, costo = camino_mas_corto(red, equipo, 'MongoDB')
        if mejor_costo is None or costo < mejor_costo:
            mejor_equipo = equipo
            mejor_camino = camino
            mejor_costo = costo
print(mejor_equipo, ':', ' -> '.join(mejor_camino), '| costo:', mejor_costo)

print('\n--- g. La impresora pasa al Router 2: se resuelve de nuevo ---')
# CONSULTA G. Cambiamos la red: quitamos el cable de la impresora al switch y lo conectamos a Router
# 2. Las rutas anteriores pueden dejar de ser las mejores.
red.delete_edge('Switch 1', 'Impresora')
red.add_edge(22, 'Router 2', 'Impresora')
print('\nPunto b:')
resolver_b(red)
print('\nPunto c:')
resolver_c(red)
