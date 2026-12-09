# ESTRUCTURA AUXILIAR
# Grafo: una red de puntos y conexiones
#
# PARA QUÉ SIRVE
# Un punto representa, por ejemplo, una habitación o un personaje. Una conexión indica que se
# puede pasar de un punto a otro, y su peso dice cuánto cuesta ese paso.
#
# CÓMO LEERLA
# DFS explora una rama antes de volver; BFS visita por capas. Dijkstra busca rutas de menor costo;
# Kruskal busca conexiones baratas para unir la red sin vueltas cerradas.
#

from typing import Any, Optional
from lista_ordenada import List
from cola_recorridos import Queue
from pila_caminos import Stack
from heap_prioridades import HeapMin

class Graph(List):

    class _nodeVertex():

        # Crea un punto de la red: guarda nombre y datos, empieza sin conexiones y sin marca de
        # visitado.
        def __init__(self, value, other_values=None):
            self.value = value
            self.other_values = other_values
            self.edges = List()
            self.visited = False

            # Devuelve el destino de una conexión. La lista usa ese nombre para encontrar o eliminar
            # un enlace.
            def _sort_by_destination(item):
                return item.destination

            self.edges.add_criterion('destination', _sort_by_destination)

        # Define qué texto se muestra al imprimir este punto o conexión, en lugar de mostrar la
        # dirección del objeto.
        def __str__(self):
            return f"{self.value}"

    class _nodeEdge():

        # Crea una conexión: guarda a dónde lleva y cuál es su costo.
        def __init__(self, weight, destination):
            self.weight = weight
            self.destination = destination

        # Define qué texto se muestra al imprimir este punto o conexión, en lugar de mostrar la
        # dirección del objeto.
        def __str__(self):
            return f"weight: {self.weight} -> destination: {self.destination}"

    # Crea una red vacía y guarda si los enlaces tienen un solo sentido o los dos.
    def __init__(self, is_dir=True):
        self.is_dir = is_dir

        # Devuelve el nombre del punto. La lista usa ese dato para ordenar o buscar objetos por
        # nombre.
        def sort_by_value(item):
            return item.value

        self.add_criterion('value', sort_by_value)

    # Recibe nombre y datos de un punto, crea su registro con una lista de conexiones vacía y lo
    # agrega a la red.
    def add_vertex(self, value: Any, other_values: Any = None) -> None:
        node_vertex = self._nodeVertex(value, other_values)
        self.append(node_vertex)

    # Recibe peso, origen y destino. Agrega el enlace entre puntos existentes y también la vuelta
    # cuando la red no es dirigida.
    def add_edge(self, weight: Any, origin: Any, destination: Any) -> None:

        pos_origin = self.search(origin, 'value')
        if pos_origin is None:
            print('no existe origien')
            return

        pos_destination = self.search(destination, 'value')
        if pos_destination is None:
            print('no existe el destino')
            return

        node_edge = self._nodeEdge(weight, destination)
        self[pos_origin].edges.append(node_edge)

        if origin != destination and not self.is_dir:
            node_edge = self._nodeEdge(weight, origin)
            self[pos_destination].edges.append(node_edge)

    # Quita el punto y limpia las conexiones que lo mencionaban desde otros puntos.
    def delete_vertex(self, value):
        result = self.delete_value(value, 'value')

        for vertex in self:
            vertex.edges.delete_value(value, 'destination')

        return result

    # Recibe origen y destino para quitar su conexión. En redes de doble sentido borra también el
    # enlace inverso.
    def delete_edge(self, origin, destination) -> Optional[Any]:
        pos_origin = self.search(origin, 'value')
        if pos_origin is None:
            print('no existe origien')
            return

        result  = self[pos_origin].edges.delete_value(destination, 'destination')

        if not self.is_dir:
            pos_destination = self.search(destination, 'value')
            if pos_destination is not None:
                self[pos_destination].edges.delete_value(origin, 'destination')

        return result

    # Muestra los puntos guardados y las conexiones de cada uno. Sirve para comprobar qué red se
    # cargó antes de consultar rutas.
    def show(self):
        for vertex in self:
            print(vertex)
            if len(vertex.edges) > 0:
                print('aristas ->')
                for edge in vertex.edges:
                    print(edge)

    # Recibe el punto inicial y muestra una exploración en profundidad: sigue una rama hasta donde
    # puede antes de volver y probar otra.
    def deep_show(self, origin) -> None:

        # Marca el punto antes de explorar sus vecinos. Eso evita volver indefinidamente por una
        # vuelta cerrada de la red.
        def _deep_show(origin) -> None:
            pos_origin = self.search(origin, 'value')
            if pos_origin is not None:
                visited = self[pos_origin].visited
                if not visited:
                    self[pos_origin].visited = True
                    print(self[pos_origin].value)
                    edges = self[pos_origin].edges
                    for edge in edges:
                        _deep_show(edge.destination)

        for vertex in self:
            vertex.visited = False

        _deep_show(origin)

    # Recibe el inicio y visita por capas: primero sus vecinos, después los vecinos de ellos. En la
    # versión de diccionarios puede imprimir repetidos porque marca recién al retirar de la cola.
    def amplitude_show(self, origin) -> None:
        for vertex in self:
            vertex.visited = False

        pending_queue = Queue()
        pos_origin = self.search(origin, 'value')
        if pos_origin is not None:
            visited = self[pos_origin].visited
            if not visited:
                pending_queue.arrive(self[pos_origin])
                while pending_queue.size() > 0:
                    vertex = pending_queue.attention()
                    if not vertex.visited:
                        vertex.visited = True
                        print(vertex.value)
                        edges = vertex.edges
                        for edge in edges:
                            pos_next_vertex = self.search(edge.destination, 'value')
                            pending_queue.arrive(self[pos_next_vertex])

    # Recibe el punto inicial y calcula el costo mínimo hasta los demás. Guarda también por qué
    # punto se llegó, para reconstruir después la ruta. Sólo sirve con pesos no negativos.
    def dijkstra(self, origin):
        from math import inf

        # Guardamos pendientes por distancia: el menor costo sale primero. Cada dato también guarda
        # su nombre y el punto por el que se llegó.
        no_visited = HeapMin()
        path = Stack()

        for vertex in self:
            distance = 0 if vertex.value == origin else inf
            no_visited.arrive([vertex.value, vertex, None], distance)

        while no_visited.size() > 0:
            vertex = no_visited.attention()
            costo_nodo_actual = vertex[0]
            path.push([vertex[1][0], costo_nodo_actual, vertex[1][2]])
            edges = vertex[1][1].edges
            for edge in edges:
                pos = no_visited.search(edge.destination)
                if pos is not None:
                    if costo_nodo_actual + edge.weight < no_visited.elements[pos][0]:
                        no_visited.elements[pos][1][2] = vertex[1][0]
                        no_visited.change_priority(pos, costo_nodo_actual + edge.weight)
        return path

    # Elige conexiones baratas que unan grupos distintos y no formen vueltas. Devuelve un árbol o
    # bosque de expansión mínima según esta implementación.
    def kruskal(self, origin_vertex):
        # Localiza el grupo de conexiones que contiene el nombre. Busca dentro de cadenas de texto,
        # lo que limita los nombres que se pueden usar con seguridad.
        def search_in_forest(forest, value):
            for index, tree in enumerate(forest):
                if value in tree:
                    return index

        # Empezamos con un grupo por punto y vamos uniéndolos con las conexiones más baratas, sin
        # cerrar ciclos.
        forest = []
        edges = HeapMin()
        for vertex in self:
            forest.append(vertex.value)
            for edge in vertex.edges:
                edges.arrive([vertex.value, edge.destination], edge.weight)

        while len(forest) > 1 and edges.size() > 0:
            edge = edges.attention()
            origin = search_in_forest(forest, edge[1][0])
            destination = search_in_forest(forest, edge[1][1])
            if origin is not None and destination is not None:
                if origin != destination:
                    if origin > destination:
                        vertex_origin = forest.pop(origin)
                        vertex_destination = forest.pop(destination)
                    else:
                        vertex_destination = forest.pop(destination)
                        vertex_origin = forest.pop(origin)

                    if '-' not in vertex_origin and '-' not in vertex_destination:
                        forest.append(f'{vertex_origin}-{vertex_destination}-{edge[0]}')
                    elif '-' not in vertex_destination:
                        forest.append(vertex_origin+';'+f'{edge[1][0]}-{vertex_destination}-{edge[0]}')
                    elif '-' not in vertex_origin:
                        forest.append(vertex_destination+';'+f'{vertex_origin}-{edge[1][1]}-{edge[0]}')
                    else:
                        forest.append(vertex_origin+';'+vertex_destination+';'+f'{edge[1][0]}-{edge[1][1]}-{edge[0]}')

        from_vertex = search_in_forest(forest, origin_vertex)

        return forest[from_vertex] if from_vertex is not None else forest

    # Recibe dos nombres y devuelve True si hay alguna secuencia de conexiones entre ellos. No
    # calcula todavía el camino más barato.
    def exist_path(self, origin, destination):
        # Explora vecinos sin volver por los ya visitados. Se detiene con True en cuanto alcanza el
        # destino.
        def __exist_path(graph, origin, destination):
            result = False
            vertex_pos = graph.search(origin, 'value')
            if vertex_pos is not None:
                if not graph[vertex_pos].visited:
                    graph[vertex_pos].visited = True
                    if graph[vertex_pos].value == destination:
                        return True
                    else:
                        for edge in graph[vertex_pos].edges:
                            destination_edge_pos = graph.search(edge.destination, 'value')
                            if not graph[destination_edge_pos].visited:
                                result = __exist_path(graph, graph[destination_edge_pos].value, destination)
                                if result:
                                    break
            return result

        for vertex in self:
            vertex.visited = False

        result = __exist_path(self, origin, destination)
        return result

# DEMOSTRACIÓN DEL MÓDULO. Desde aquí se cargan datos de prueba. Estas líneas también se ejecutan al
# importar este archivo y pueden producir texto antes de la salida del ejercicio.
g = Graph(is_dir=False)

g.add_vertex('T')
g.add_vertex('Z')
g.add_vertex('X')
g.add_vertex('R')
g.add_vertex('F')

g.add_edge(6, 'T', 'X')
g.add_edge(3, 'T', 'F')
g.add_edge(8, 'T', 'R')
g.add_edge(2, 'F', 'X')
g.add_edge(2, 'F', 'R')
g.add_edge(5, 'X', 'R')
g.add_edge(9, 'X', 'Z')
g.add_edge(4, 'R', 'Z')

exist_path = g.exist_path('T', 'C')

if exist_path:
    paths = g.dijkstra('T')

    destination = 'Z'

    peso_total = None

    camino_completo = []

    while paths.size() > 0:
        value = paths.pop()
        if value[0] == destination:
            if peso_total is None:
                peso_total = value[1]
            camino_completo.append(value[0])
            destination = value[2]
    camino_completo.reverse()
    print(f'el camino mas corto es: {"-".join(camino_completo)} con un costo de {peso_total}')

print()
min_tree = g.kruskal('T')

print(min_tree)
peso_total = 0
for edge in min_tree.split(';'):
    origin, destination, weight = edge.split('-')
    print(f'origin {origin} destination {destination}')
    peso_total += int(weight)
print(f'peso total: {peso_total}')
