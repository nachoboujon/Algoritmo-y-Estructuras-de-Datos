# EJERCICIO
# Relaciones y caminos entre personajes
#
# PARA QUÉ SIRVE
# Consultar conexiones mínimas, episodios compartidos y caminos entre personajes de Star Wars.
#
# DATOS QUE USA
# Los personajes y sus relaciones se importan de datos/personajes_star_wars.py. Cada relación pesa
# la cantidad de episodios compartidos.
#
# IDEA PARA ENTENDERLO
# Los grupos de personajes se unen mediante conexiones baratas. Para buscar una ruta se guardan y
# después se siguen los personajes anteriores del recorrido.
#
# QUÉ VAS A VER
# Se imprimen árboles de conexiones, parejas con el máximo de episodios y rutas como C-3PO a
# R2-D2.
#
# EJEMPLO PARA SEGUIRLO
# Aquí ruta mínima significa menor suma de episodios compartidos. No significa la relación más
# fuerte entre personajes.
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

with contextlib.redirect_stdout(io.StringIO()):
    from grafo_objetos import Graph
from heap_prioridades import HeapMin

# PASO 1. Los nombres y sus conexiones se guardan en un archivo de datos Python separado para no
# mezclar el catálogo con las consultas.
from personajes_star_wars import personajes, relaciones

grafo = Graph(is_dir=False)

for nombre in personajes:
    grafo.add_vertex(nombre)

for personaje1, personaje2, episodios in relaciones:
    grafo.add_edge(episodios, personaje1, personaje2)

# Recibe los grupos del bosque y un personaje. Devuelve la posición del grupo que lo contiene para
# poder unirlo con otro.
def buscar_arbol(bosque, nombre):
    for posicion in range(len(bosque)):
        if nombre in bosque[posicion]:
            return posicion

# Recibe un grafo y un personaje. Une grupos sin crear ciclos y devuelve las conexiones del grupo
# que contiene a ese personaje.
def arbol_expansion_minima(grafo, origen):
    # Al principio cada personaje forma su propio grupo. Kruskal irá uniendo grupos mediante las
    # conexiones de menor peso.
    bosque = []
    for vertice in grafo:
        bosque.append([vertice.value])

    # Guardamos las conexiones ordenadas por prioridad: la de menor cantidad de episodios se examina
    # primero.
    aristas = HeapMin()
    for vertice in grafo:
        for arista in vertice.edges:
            aristas.arrive([vertice.value, arista.destination], arista.weight)

    elegidas = []
    while aristas.size() > 0 and len(bosque) > 1:
        peso, par = aristas.attention()
        pos_origen = buscar_arbol(bosque, par[0])
        pos_destino = buscar_arbol(bosque, par[1])
        # Aceptamos el enlace sólo si conecta grupos diferentes. Si ya estaban unidos, el enlace
        # formaría una vuelta y no hace falta.
        if pos_origen != pos_destino:
            bosque[pos_origen] = bosque[pos_origen] + bosque[pos_destino]
            bosque.pop(pos_destino)
            elegidas.append([par[0], par[1], peso])

    # Puede haber varios grupos sin conexión entre sí. Nos quedamos con el que contiene al personaje
    # pedido como origen.
    arbol = bosque[buscar_arbol(bosque, origen)]
    resultado = []
    for arista in elegidas:
        if arista[0] in arbol:
            resultado.append(arista)
    return resultado

# Recibe las conexiones elegidas, muestra sus dos personajes y suma el peso total.
def mostrar_arbol(arbol):
    peso_total = 0
    for origen, destino, peso in arbol:
        print(origen, '<->', destino, '| episodios:', peso)
        peso_total += peso
    print('Peso total:', peso_total)

# Busca el mayor peso y muestra las parejas que lo alcanzan sin imprimir dos veces la misma
# relación.
def maximo_de_episodios(grafo):
    maximo = 0
    for vertice in grafo:
        for arista in vertice.edges:
            if arista.weight > maximo:
                maximo = arista.weight
    print('Máximo de episodios que comparten dos personajes:', maximo)
    print('Pares que lo comparten:')
    for vertice in grafo:
        for arista in vertice.edges:
            # Un grafo de dos sentidos guarda dos veces cada relación. La comparación de nombres
            # evita imprimir la misma pareja dos veces.
            if arista.weight == maximo and vertice.value < arista.destination:
                print(vertice.value, '-', arista.destination)

# Recibe origen y destino. Si están conectados, muestra la secuencia de personajes de la ruta y la
# suma de sus pesos; si no, muestra un aviso.
def camino_mas_corto(grafo, origen, destino):
    # Antes de calcular la ruta comprobamos que el destino sea alcanzable. Si no, se muestra el
    # aviso y esta consulta termina.
    if not grafo.exist_path(origen, destino):
        print('No hay camino entre', origen, 'y', destino)
        return
    caminos = grafo.dijkstra(origen)
    peso_total = None
    camino = []
    while caminos.size() > 0:
        valor = caminos.pop()
        # Seguimos los registros de la ruta en sentido inverso: cada uno dice cuál fue el personaje
        # anterior. El primer costo encontrado es el costo total al destino original.
        if valor[0] == destino:
            if peso_total is None:
                peso_total = valor[1]
            camino.append(valor[0])
            # La próxima búsqueda será el personaje anterior del camino, no otro destino elegido por
            # el usuario.
            destino = valor[2]
    camino.reverse()
    print('Camino:', ' -> '.join(camino))
    print('Costo total:', peso_total)

# Muestra personajes que comparten la cantidad pedida de episodios con otro. Por defecto busca
# relaciones de 9 episodios.
def personajes_en_todos_los_episodios(grafo, cantidad=9):
    for vertice in grafo:
        for arista in vertice.edges:
            # Si dos personajes comparten los 9 episodios, ambos aparecen en esos 9 según los datos
            # cargados. Dejamos de revisar para no mostrar el mismo nombre otra vez.
            if arista.weight == cantidad:
                print(vertice.value)
                break

print('Personajes cargados:', len(grafo))

for personaje in ['C-3PO', 'Yoda', 'Leia']:
    print('\n--- Árbol de expansión mínimo desde', personaje, '---')
    mostrar_arbol(arbol_expansion_minima(grafo, personaje))

print('\n--- Máximo de episodios compartidos ---')
maximo_de_episodios(grafo)

print('\n--- Camino más corto de C-3PO a R2-D2 ---')
camino_mas_corto(grafo, 'C-3PO', 'R2-D2')

print('\n--- Camino más corto de Yoda a Darth Vader ---')
camino_mas_corto(grafo, 'Yoda', 'Darth Vader')

print('\n--- Personajes que aparecieron en los 9 episodios ---')
personajes_en_todos_los_episodios(grafo)
