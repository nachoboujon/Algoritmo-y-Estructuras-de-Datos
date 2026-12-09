# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/ejercicio_2_starwars.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Relaciona personajes de Star Wars por episodios compartidos.
# Origen: ejercicio_2_starwars.py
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

# graph.py ejecuta código de prueba cuando se importa (imprime cosas), por eso se silencia
with contextlib.redirect_stdout(io.StringIO()):
    # Carga Graph desde graph para reutilizar sus operaciones.
    from grafo_objetos import Graph          # el grafo del profe
# Carga HeapMin desde heap para reutilizar sus operaciones.
from heap_prioridades import HeapMin             # el heap del profe

# Carga personajes, relaciones desde starwars_data para reutilizar sus operaciones.
from personajes_star_wars import personajes, relaciones


# ---------------------------------------------------------------
# Carga del grafo no dirigido
# vértice = nombre del personaje, arista = episodios en los que aparecieron juntos
# ---------------------------------------------------------------
# Guarda en grafo un grafo nuevo con el sentido de conexiones indicado.
grafo = Graph(is_dir=False)

# Recorre personajes; en cada vuelta guarda el elemento en nombre.
# Recorre personajes; en cada vuelta nombre recibe el elemento correspondiente.
for nombre in personajes:
    grafo.add_vertex(nombre)

# Recorre relaciones; en cada vuelta guarda el elemento en (personaje1, personaje2, episodios).
# Recorre relaciones; en cada vuelta (personaje1, personaje2, episodios) recibe el elemento
# correspondiente.
for personaje1, personaje2, episodios in relaciones:
    grafo.add_edge(episodios, personaje1, personaje2)


# ---------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------
# Encuentra la posición del componente del bosque que contiene al personaje.
# Parámetro bosque: componentes que Kruskal va uniendo para construir un bosque mínimo.
def buscar_arbol(bosque, nombre):
    # devuelve la posición del árbol del bosque que contiene al personaje
    # Recorre range(len(bosque)); en cada vuelta posicion recibe el elemento correspondiente.
    for posicion in range(len(bosque)):
        # Ejecuta esta rama cuando se cumple: nombre in bosque[posicion].
        if nombre in bosque[posicion]:
            # Entrega a quien llamó la función posicion.
            return posicion


# Aplica Kruskal: extrae aristas de menor peso y une componentes distintos evitando ciclos.
# Parámetro origen: nombre del vértice de partida.
def arbol_expansion_minima(grafo, origen):
    # Kruskal. Se hace acá y no con grafo.kruskal() porque ese separa los nombres con "-"
    # y C-3PO, R2-D2 y BB-8 ya tienen guión en el nombre.
    # Guarda en bosque una lista vacía.
    bosque = []                                   # al principio cada vértice es un árbol
    # Recorre grafo; en cada vuelta guarda el elemento en vertice.
    # Recorre grafo; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in grafo:
        # Agrega [vertice.value] al final de bosque.
        bosque.append([vertice.value])

    # Guarda en aristas una cola de prioridad mínima, inicialmente vacía.
    aristas = HeapMin()                           # heap con todas las aristas, la de menor peso sale primero
    # Recorre grafo; en cada vuelta guarda el elemento en vertice.
    # Recorre grafo; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in grafo:
        # Revisa las aristas que salen del vértice actual.
        # Recorre vertice.edges; en cada vuelta arista recibe el elemento correspondiente.
        for arista in vertice.edges:
            # Incorpora el dato a aristas; se atiende según el orden o la prioridad de esa estructura.
            aristas.arrive([vertice.value, arista.destination], arista.weight)

    # Inicializa elegidas como lista vacía para acumular elementos.
    # Guarda en elegidas una lista vacía.
    elegidas = []                                 # aristas que quedan en el árbol: [origen, destino, peso]
    # Extrae las aristas más baratas mientras queden conexiones y componentes por unir.
    # Continúa uniendo componentes mientras queden aristas y más de un árbol.
    while aristas.size() > 0 and len(bosque) > 1:
        # Desempaqueta el resultado en peso, par, respetando ese mismo orden.
        peso, par = aristas.attention()
        # Posición del vértice de origen dentro de la lista; cero también es una posición válida.
        pos_origen = buscar_arbol(bosque, par[0])
        # Posición del vértice de destino dentro de la lista; None significa que no fue encontrado.
        pos_destino = buscar_arbol(bosque, par[1])
        # Une componentes distintos: aceptar esta arista no crea un ciclo.
        # Ejecuta esta rama cuando se cumple: pos_origen != pos_destino.
        if pos_origen != pos_destino:             # si están en árboles distintos, se unen (así no hay ciclos)
            # Actualiza bosque[pos_origen] con el cálculo bosque[pos_origen] + bosque[pos_destino].
            bosque[pos_origen] = bosque[pos_origen] + bosque[pos_destino]
            bosque.pop(pos_destino)
            # Agrega [par[0], par[1], peso] al final de elegidas.
            elegidas.append([par[0], par[1], peso])

    # me quedo con las aristas del árbol que contiene al vértice de origen
    # Guarda en arbol el dato de bosque ubicado en la posición o clave buscar_arbol(bosque, origen).
    arbol = bosque[buscar_arbol(bosque, origen)]
    # Acumula los elementos que cumplen la consulta.
    # Guarda en resultado una lista vacía.
    resultado = []
    # Recorre elegidas; en cada vuelta guarda el elemento en arista.
    # Recorre elegidas; en cada vuelta arista recibe el elemento correspondiente.
    for arista in elegidas:
        # Ejecuta esta rama cuando se cumple: arista[0] in arbol.
        if arista[0] in arbol:
            # Agrega arista al final de resultado.
            resultado.append(arista)
    # Entrega a quien llamó la función resultado.
    return resultado


# Imprime las aristas elegidas y acumula su peso total.
# Parámetro arbol: árbol que se consulta o construye.
def mostrar_arbol(arbol):
    # Guarda en peso_total 0.
    peso_total = 0
    # Recorre arbol; en cada vuelta guarda el elemento en (origen, destino, peso).
    # Recorre arbol; en cada vuelta (origen, destino, peso) recibe el elemento correspondiente.
    for origen, destino, peso in arbol:
        print(origen, '<->', destino, '| episodios:', peso)
        # Suma peso en peso_total para acumular el resultado.
        peso_total += peso
    print('Peso total:', peso_total)


# Obtiene el mayor peso y muestra una vez cada pareja que lo alcanza.
def maximo_de_episodios(grafo):
    # Guarda en maximo 0.
    maximo = 0
    # Recorre grafo; en cada vuelta guarda el elemento en vertice.
    # Recorre grafo; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in grafo:
        # Revisa las aristas que salen del vértice actual.
        # Recorre vertice.edges; en cada vuelta arista recibe el elemento correspondiente.
        for arista in vertice.edges:
            # Ejecuta esta rama cuando se cumple: arista.weight > maximo.
            if arista.weight > maximo:
                # Guarda en maximo arista.weight de arista.
                maximo = arista.weight
    print('Máximo de episodios que comparten dos personajes:', maximo)
    print('Pares que lo comparten:')
    # Recorre grafo; en cada vuelta guarda el elemento en vertice.
    # Recorre grafo; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in grafo:
        # Revisa las aristas que salen del vértice actual.
        # Recorre vertice.edges; en cada vuelta arista recibe el elemento correspondiente.
        for arista in vertice.edges:
            # la arista está en los dos vértices (grafo no dirigido), se muestra una sola vez
            # Ejecuta esta rama cuando se cumple: arista.weight == maximo and vertice.value <
            # arista.destination.
            if arista.weight == maximo and vertice.value < arista.destination:
                print(vertice.value, '-', arista.destination)


# Calcula un camino de costo mínimo y reconstruye la secuencia mediante predecesores.
# Parámetro origen: nombre del vértice de partida.
# Parámetro destino: nombre del vértice de llegada.
def camino_mas_corto(grafo, origen, destino):
    # usa dijkstra del profe y arma el camino igual que en su graph.py
    # Ejecuta esta rama cuando se cumple: not grafo.exist_path(origen, destino).
    if not grafo.exist_path(origen, destino):
        print('No hay camino entre', origen, 'y', destino)
        # Termina esta llamada sin entregar un valor explícito.
        return
    # Guarda en caminos los resultados de distancia y predecesor calculados por Dijkstra.
    caminos = grafo.dijkstra(origen)
    # Guarda en peso_total None, que indica ausencia de dato o de nodo.
    peso_total = None
    # Acumula el recorrido desde destino hacia origen; luego se invierte.
    # Guarda en camino una lista vacía.
    camino = []
    # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
    # Repite el bloque mientras se cumpla caminos.size() > 0.
    while caminos.size() > 0:
        # Guarda en valor el elemento retirado de caminos desde la posición indicada o, sin índice,
        # desde el final.
        valor = caminos.pop()                     # [vértice, costo, vértice anterior]
        # Ejecuta esta rama cuando se cumple: valor[0] == destino.
        if valor[0] == destino:
            # Si peso_total no existe, aplica el caso vacío o el final de esta búsqueda.
            if peso_total is None:
                # Guarda en peso_total el dato de valor ubicado en la posición o clave 1.
                peso_total = valor[1]
            # Agrega valor[0] al final de camino.
            camino.append(valor[0])
            # Guarda en destino el dato de valor ubicado en la posición o clave 2.
            destino = valor[2]
    camino.reverse()
    print('Camino:', ' -> '.join(camino))
    print('Costo total:', peso_total)


# Muestra personajes que tienen una relación con el peso igual a la cantidad de episodios.
def personajes_en_todos_los_episodios(grafo, cantidad=9):
    # si dos personajes comparten los 9 episodios, los dos aparecieron en los 9
    # Recorre grafo; en cada vuelta vertice recibe el elemento correspondiente.
    for vertice in grafo:
        # Revisa las aristas que salen del vértice actual.
        # Recorre vertice.edges; en cada vuelta arista recibe el elemento correspondiente.
        for arista in vertice.edges:
            # Ejecuta esta rama cuando se cumple: arista.weight == cantidad.
            if arista.weight == cantidad:
                print(vertice.value)
                # Termina el ciclo actual: ya no necesita seguir revisando sus elementos.
                break


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
print('Personajes cargados:', len(grafo))

# Recorre ['C-3PO', 'Yoda', 'Leia']; en cada vuelta guarda el elemento en personaje.
# Recorre ['C-3PO', 'Yoda', 'Leia']; en cada vuelta personaje recibe el elemento correspondiente.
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
