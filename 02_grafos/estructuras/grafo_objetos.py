# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/graph.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Implementa un grafo con listas de adyacencia, recorridos, Dijkstra y Kruskal.
# Origen: graph.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga Any, Optional desde typing para reutilizar sus operaciones.
from typing import Any, Optional
# Carga List desde list para reutilizar sus operaciones.
from lista_ordenada import List
# Carga Queue desde queue_ para reutilizar sus operaciones.
from cola_recorridos import Queue
# Carga Stack desde stack para reutilizar sus operaciones.
from pila_caminos import Stack
# Carga HeapMin desde heap para reutilizar sus operaciones.
from heap_prioridades import HeapMin



# Grafo basado en listas de adyacencia: cada vértice guarda sus conexiones.
class Graph(List):


    # Vértice: nombre, datos adicionales, aristas y marca de visitado.
    class _nodeVertex():

        # Inicializa los atributos que usará cada nueva instancia de _nodeVertex.
        # Parámetro value: valor que se almacena, busca o elimina según la operación.
        def __init__(self, value, other_values=None):
            # Actualiza la clave o valor del nodo con value.
            self.value = value
            # Actualiza los datos adicionales asociados a la clave del nodo con other_values.
            self.other_values = other_values
            # Actualiza self.edges con el resultado de List con los argumentos indicados.
            self.edges = List()
            # Actualiza self.visited con False, para desactivar esta condición.
            self.visited = False

            # Extrae el destino de la arista para ordenar o buscar conexiones.
            def _sort_by_destination(item):
                # Entrega a quien llamó la función item.destination de item.
                return item.destination

            self.edges.add_criterion('destination', _sort_by_destination)

        # Define el texto que devuelve str() y que muestra print() para este objeto.
        def __str__(self):
            # Entrega a quien llamó la función f'{self.value}'.
            return f"{self.value}"

    # Arista: destino y peso o costo de la conexión.
    class _nodeEdge():

        # Inicializa los atributos que usará cada nueva instancia de _nodeEdge.
        def __init__(self, weight, destination):
            # Actualiza self.weight con weight.
            self.weight = weight
            # Actualiza self.destination con destination.
            self.destination = destination

        # Define el texto que devuelve str() y que muestra print() para este objeto.
        def __str__(self):
            # Entrega a quien llamó la función f'weight: {self.weight} -> destination:
            # {self.destination}'.
            return f"weight: {self.weight} -> destination: {self.destination}"

    # Inicializa los atributos que usará cada nueva instancia de Graph.
    def __init__(self, is_dir=True):
        # Actualiza self.is_dir con is_dir.
        self.is_dir = is_dir

        # Extrae el nombre del vértice como criterio de búsqueda.
        def sort_by_value(item):
            # Entrega a quien llamó la función la clave o valor del nodo de item.
            return item.value

        self.add_criterion('value', sort_by_value)


    # Crea un vértice con nombre y datos y lo agrega al grafo.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def add_vertex(self, value: Any, other_values: Any = None) -> None:
        # Guarda en node_vertex el resultado de self._nodeVertex con los argumentos indicados.
        node_vertex = self._nodeVertex(value, other_values)
        # Agrega node_vertex al final de self.
        self.append(node_vertex)

    # Conecta vértices existentes; en grafos no dirigidos agrega también la conexión inversa.
    # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
    def add_edge(self, weight: Any, origin: Any, destination: Any) -> None:

        # Guarda en pos_origin el resultado de buscar en self; comprobá si existe antes de usarlo.
        pos_origin = self.search(origin, 'value')
        # Si pos_origin no existe, aplica el caso vacío o el final de esta búsqueda.
        if pos_origin is None:
            print('no existe origien')
            # Termina esta llamada sin entregar un valor explícito.
            return

        # Guarda en pos_destination el resultado de buscar en self; comprobá si existe antes de usarlo.
        pos_destination = self.search(destination, 'value')
        # Si pos_destination no existe, aplica el caso vacío o el final de esta búsqueda.
        if pos_destination is None:
            print('no existe el destino')
            # Termina esta llamada sin entregar un valor explícito.
            return

        # Guarda en node_edge el resultado de self._nodeEdge con los argumentos indicados.
        node_edge = self._nodeEdge(weight, destination)
        # Agrega node_edge al final de self[pos_origin].edges.
        self[pos_origin].edges.append(node_edge)

        # Ejecuta esta rama cuando se cumple: origin != destination and (not self.is_dir).
        if origin != destination and not self.is_dir:
            # Guarda en node_edge el resultado de self._nodeEdge con los argumentos indicados.
            node_edge = self._nodeEdge(weight, origin)
            # Agrega node_edge al final de self[pos_destination].edges.
            self[pos_destination].edges.append(node_edge)

    # Quita el vértice y las aristas que llegaban a él.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def delete_vertex(self, value):
        # Guarda en result el resultado de self.delete_value con los argumentos indicados.
        result = self.delete_value(value, 'value')

        #limpiar aristas
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            # self.delete_edge(vertex.value, value)
            vertex.edges.delete_value(value, 'destination')

        # Entrega a quien llamó la función result.
        return result

    # Quita la conexión y, si el grafo no es dirigido, también su inversa.
    # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
    def delete_edge(self, origin, destination) -> Optional[Any]:
        # Guarda en pos_origin el resultado de buscar en self; comprobá si existe antes de usarlo.
        pos_origin = self.search(origin, 'value')
        # Si pos_origin no existe, aplica el caso vacío o el final de esta búsqueda.
        if pos_origin is None:
            print('no existe origien')
            # Termina esta llamada sin entregar un valor explícito.
            return

        # Guarda en result el resultado de self[pos_origin].edges.delete_value con los argumentos
        # indicados.
        result  = self[pos_origin].edges.delete_value(destination, 'destination')

        # Ejecuta esta rama cuando se cumple: not self.is_dir.
        if not self.is_dir:
            # Guarda en pos_destination el resultado de buscar en self; comprobá si existe antes de
            # usarlo.
            pos_destination = self.search(destination, 'value')
            # Continúa sólo si pos_destination contiene un dato o nodo existente.
            if pos_destination is not None:
                self[pos_destination].edges.delete_value(origin, 'destination')

        # Entrega a quien llamó la función result.
        return result

    # Muestra cada vértice y sus aristas.
    def show(self):
        # Recorre self; en cada vuelta guarda el elemento en vertex.
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            print(vertex)
            # Ejecuta esta rama cuando se cumple: len(vertex.edges) > 0.
            if len(vertex.edges) > 0:
                print('aristas ->')
                # Revisa las aristas que salen del vértice actual.
                # Recorre vertex.edges; en cada vuelta edge recibe el elemento correspondiente.
                for edge in vertex.edges:
                    print(edge)

    # Recorre en profundidad (DFS) con recursión y marcas para evitar repeticiones.
    # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
    def deep_show(self, origin) -> None:

        # Marca el vértice, lo muestra y explora sus vecinos todavía no visitados.
        # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
        def _deep_show(origin) -> None:
            # Guarda en pos_origin el resultado de buscar en self; comprobá si existe antes de usarlo.
            pos_origin = self.search(origin, 'value')
            # Continúa sólo si pos_origin contiene un dato o nodo existente.
            if pos_origin is not None:
                # Guarda en visited self[pos_origin].visited de self[pos_origin].
                visited = self[pos_origin].visited
                # Ejecuta esta rama cuando se cumple: not visited.
                if not visited:
                    # Actualiza self[pos_origin].visited con True, para activar esta condición.
                    self[pos_origin].visited = True
                    print(self[pos_origin].value)
                    # Guarda en edges self[pos_origin].edges de self[pos_origin].
                    edges = self[pos_origin].edges
                    # Recorre edges; en cada vuelta guarda el elemento en edge.
                    # Recorre edges; en cada vuelta edge recibe el elemento correspondiente.
                    for edge in edges:
                        _deep_show(edge.destination)

        # Recorre self; en cada vuelta guarda el elemento en vertex.
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            # Actualiza vertex.visited con False, para desactivar esta condición.
            vertex.visited = False

        _deep_show(origin)

    # Recorre en amplitud (BFS) usando una cola y marcas de visitado.
    # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
    def amplitude_show(self, origin) -> None:
        # Recorre self; en cada vuelta guarda el elemento en vertex.
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            # Actualiza vertex.visited con False, para desactivar esta condición.
            vertex.visited = False

        # Guarda en pending_queue una cola FIFO vacía para procesar los pendientes por orden de llegada.
        pending_queue = Queue()
        # Guarda en pos_origin el resultado de buscar en self; comprobá si existe antes de usarlo.
        pos_origin = self.search(origin, 'value')
        # Continúa sólo si pos_origin contiene un dato o nodo existente.
        if pos_origin is not None:
            # Guarda en visited self[pos_origin].visited de self[pos_origin].
            visited = self[pos_origin].visited
            # Ejecuta esta rama cuando se cumple: not visited.
            if not visited:
                # Incorpora el dato a pending_queue; se atiende según el orden o la prioridad de esa
                # estructura.
                pending_queue.arrive(self[pos_origin])
                # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
                # Repite el bloque mientras se cumpla pending_queue.size() > 0.
                while pending_queue.size() > 0:
                    # print()
                    # pending_queue.show()
                    # input()
                    # print()
                    # Guarda en vertex el próximo dato que atiende pending_queue según el orden de esa
                    # estructura.
                    vertex = pending_queue.attention()
                    # Ejecuta esta rama cuando se cumple: not vertex.visited.
                    if not vertex.visited:
                        # Actualiza vertex.visited con True, para activar esta condición.
                        vertex.visited = True
                        print(vertex.value)
                        # Guarda en edges vertex.edges de vertex.
                        edges = vertex.edges
                        # Recorre edges; en cada vuelta guarda el elemento en edge.
                        # Recorre edges; en cada vuelta edge recibe el elemento correspondiente.
                        for edge in edges:
                            # print(edge.destination)
                            # Guarda en pos_next_vertex el resultado de buscar en self; comprobá si
                            # existe antes de usarlo.
                            pos_next_vertex = self.search(edge.destination, 'value')
                            # Incorpora el dato a pending_queue; se atiende según el orden o la
                            # prioridad de esa estructura.
                            pending_queue.arrive(self[pos_next_vertex])

    # Extrae el vértice de menor distancia pendiente, mejora vecinos y guarda predecesores.
    # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
    def dijkstra(self, origin):
        # Carga inf desde math para reutilizar sus operaciones.
        from math import inf

        # Guarda en no_visited una cola de prioridad mínima, inicialmente vacía.
        no_visited = HeapMin()
        # Guarda en path una pila LIFO vacía para guardar los resultados.
        path = Stack()

        # Recorre self; en cada vuelta guarda el elemento en vertex.
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            # Guarda en distance una de dos alternativas, según se cumpla vertex.value == origin.
            distance = 0 if vertex.value == origin else inf
            # Incorpora el dato a no_visited; se atiende según el orden o la prioridad de esa
            # estructura.
            no_visited.arrive([vertex.value, vertex, None], distance)

        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla no_visited.size() > 0.
        while no_visited.size() > 0:
            # for element in no_visited.elements:
            #     print(element)
            # print()
            # input()
            # Guarda en vertex el próximo dato que atiende no_visited según el orden de esa estructura.
            vertex = no_visited.attention()
            # Distancia definitiva del vértice que acaba de salir de la cola de prioridad.
            costo_nodo_actual = vertex[0]
            # Apila el dato en path para recuperarlo después desde la cima.
            path.push([vertex[1][0], costo_nodo_actual, vertex[1][2]])
            # Guarda en edges vertex[1][1].edges de vertex[1][1].
            edges = vertex[1][1].edges
            # Recorre edges; en cada vuelta guarda el elemento en edge.
            # Recorre edges; en cada vuelta edge recibe el elemento correspondiente.
            for edge in edges:
                # Guarda en pos el resultado de buscar en no_visited; comprobá si existe antes de
                # usarlo.
                pos = no_visited.search(edge.destination)
                # Continúa sólo si pos contiene un dato o nodo existente.
                if pos is not None:
                    # Relajación: compara el costo de pasar por este vértice con la mejor distancia
                    # conocida.
                    if costo_nodo_actual + edge.weight < no_visited.elements[pos][0]:
                        # Actualiza no_visited.elements[pos][1][2] con el dato de vertex[1] ubicado en
                        # la posición o clave 0.
                        no_visited.elements[pos][1][2] = vertex[1][0]
                        # change_priority debe recibir la prioridad anterior intacta para poder flotar.
                        no_visited.change_priority(pos, costo_nodo_actual + edge.weight)
        # Entrega a quien llamó la función path.
        return path


    # Une componentes usando aristas de menor peso; devuelve el árbol codificado como texto.
    def kruskal(self, origin_vertex):
        # Devuelve el índice del componente que contiene el valor buscado.
        # Parámetro value: valor que se almacena, busca o elimina según la operación.
        def search_in_forest(forest, value):
            # Recorre enumerate(forest); en cada vuelta guarda el elemento en (index, tree).
            # Recorre enumerate(forest); en cada vuelta (index, tree) recibe el elemento
            # correspondiente.
            for index, tree in enumerate(forest):
                # Ejecuta esta rama cuando se cumple: value in tree.
                if value in tree:
                    # Entrega a quien llamó la función index.
                    return index

        # Inicializa forest como lista vacía para acumular elementos.
        # Guarda en forest una lista vacía.
        forest = []
        # Guarda en edges una cola de prioridad mínima, inicialmente vacía.
        edges = HeapMin()
        # Recorre self; en cada vuelta guarda el elemento en vertex.
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            # Agrega vertex.value al final de forest.
            forest.append(vertex.value)
            # Revisa las aristas que salen del vértice actual.
            # Recorre vertex.edges; en cada vuelta edge recibe el elemento correspondiente.
            for edge in vertex.edges:
                # Incorpora el dato a edges; se atiende según el orden o la prioridad de esa estructura.
                edges.arrive([vertex.value, edge.destination], edge.weight)

        # print(forest)
        # for element in edges.elements:
        #     print(element )

        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Repite el bloque mientras se cumpla len(forest) > 1 and edges.size() > 0.
        while len(forest) > 1 and edges.size() > 0:
            # Guarda en edge el próximo dato que atiende edges según el orden de esa estructura.
            edge = edges.attention()
            # Guarda en origin el resultado de search_in_forest con los argumentos indicados.
            origin = search_in_forest(forest, edge[1][0])
            # Guarda en destination el resultado de search_in_forest con los argumentos indicados.
            destination = search_in_forest(forest, edge[1][1])
            # Continúa sólo si origin is not None and destination contiene un dato o nodo existente.
            if origin is not None and destination is not None:
                # Ejecuta esta rama cuando se cumple: origin != destination.
                if origin != destination:
                    # Ejecuta esta rama cuando se cumple: origin > destination.
                    if origin > destination:
                        # Guarda en vertex_origin el elemento retirado de forest desde la posición
                        # indicada o, sin índice, desde el final.
                        vertex_origin = forest.pop(origin)
                        # Guarda en vertex_destination el elemento retirado de forest desde la posición
                        # indicada o, sin índice, desde el final.
                        vertex_destination = forest.pop(destination)
                    else:
                        # Guarda en vertex_destination el elemento retirado de forest desde la posición
                        # indicada o, sin índice, desde el final.
                        vertex_destination = forest.pop(destination)
                        # Guarda en vertex_origin el elemento retirado de forest desde la posición
                        # indicada o, sin índice, desde el final.
                        vertex_origin = forest.pop(origin)


                    # Ejecuta esta rama cuando se cumple: '-' not in vertex_origin and '-' not in
                    # vertex_destination.
                    if '-' not in vertex_origin and '-' not in vertex_destination:
                        # Agrega f'{vertex_origin}-{vertex_destination}-{edge[0]}' al final de forest.
                        forest.append(f'{vertex_origin}-{vertex_destination}-{edge[0]}')
                    # Ejecuta esta rama cuando se cumple: '-' not in vertex_destination.
                    elif '-' not in vertex_destination:
                        # Agrega vertex_origin + ';' + f'{edge[1][0]}-{vertex_destination}-{edge[0]}' al
                        # final de forest.
                        forest.append(vertex_origin+';'+f'{edge[1][0]}-{vertex_destination}-{edge[0]}')
                    # Ejecuta esta rama cuando se cumple: '-' not in vertex_origin.
                    elif '-' not in vertex_origin:
                        # Agrega vertex_destination + ';' + f'{vertex_origin}-{edge[1][1]}-{edge[0]}' al
                        # final de forest.
                        forest.append(vertex_destination+';'+f'{vertex_origin}-{edge[1][1]}-{edge[0]}')
                    else:
                        # Agrega vertex_origin + ';' + vertex_destination + ';' +
                        # f'{edge[1][0]}-{edge[1][1]}-{edge[0]}' al final de forest.
                        forest.append(vertex_origin+';'+vertex_destination+';'+f'{edge[1][0]}-{edge[1][1]}-{edge[0]}')

        # Guarda en from_vertex el resultado de search_in_forest con los argumentos indicados.
        from_vertex = search_in_forest(forest, origin_vertex)

        # Entrega a quien llamó la función una de dos alternativas, según se cumpla from_vertex is not
        # None.
        return forest[from_vertex] if from_vertex is not None else forest


    # Reinicia las marcas y comprueba si puede llegar al destino por alguna secuencia de aristas.
    # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
    def exist_path(self, origin, destination):
        # Explora vecinos sin visitar y termina cuando encuentra el destino.
        # Parámetro graph: grafo sobre el que se realiza la consulta.
        # Parámetro origin: nombre del vértice desde el que comienza el recorrido.
        def __exist_path(graph, origin, destination):
            # Guarda en result False, para desactivar esta condición.
            result = False
            # Guarda en vertex_pos el resultado de buscar en graph; comprobá si existe antes de usarlo.
            vertex_pos = graph.search(origin, 'value')
            # Continúa sólo si vertex_pos contiene un dato o nodo existente.
            if vertex_pos is not None:
                # Ejecuta esta rama cuando se cumple: not graph[vertex_pos].visited.
                if not graph[vertex_pos].visited:
                    # Actualiza graph[vertex_pos].visited con True, para activar esta condición.
                    graph[vertex_pos].visited = True
                    # Ejecuta esta rama cuando se cumple: graph[vertex_pos].value == destination.
                    if graph[vertex_pos].value == destination:
                        # Entrega a quien llamó la función True, para activar esta condición.
                        return True
                    else:
                        # Revisa las aristas que salen del vértice actual.
                        # Recorre graph[vertex_pos].edges; en cada vuelta edge recibe el elemento
                        # correspondiente.
                        for edge in graph[vertex_pos].edges:
                            # Guarda en destination_edge_pos el resultado de buscar en graph; comprobá
                            # si existe antes de usarlo.
                            destination_edge_pos = graph.search(edge.destination, 'value')
                            # Ejecuta esta rama cuando se cumple: not
                            # graph[destination_edge_pos].visited.
                            if not graph[destination_edge_pos].visited:
                                # Guarda en result el resultado de __exist_path con los argumentos
                                # indicados.
                                result = __exist_path(graph, graph[destination_edge_pos].value, destination)
                                # Ejecuta esta rama cuando se cumple: result.
                                if result:
                                    # Termina el ciclo actual: ya no necesita seguir revisando sus
                                    # elementos.
                                    break
            # Entrega a quien llamó la función result.
            return result

        # Recorre self; en cada vuelta guarda el elemento en vertex.
        # Recorre self; en cada vuelta vertex recibe el elemento correspondiente.
        for vertex in self:
            # Actualiza vertex.visited con False, para desactivar esta condición.
            vertex.visited = False

        # Guarda en result el resultado de __exist_path con los argumentos indicados.
        result = __exist_path(self, origin, destination)
        # Entrega a quien llamó la función result.
        return result

# Guarda en g un grafo nuevo con el sentido de conexiones indicado.
g = Graph(is_dir=False)



g.add_vertex('T')
g.add_vertex('Z')
g.add_vertex('X')
g.add_vertex('R')
g.add_vertex('F')
# g.add_vertex(1)
# g.add_vertex(10)


g.add_edge(6, 'T', 'X')
g.add_edge(3, 'T', 'F')
g.add_edge(8, 'T', 'R')
g.add_edge(2, 'F', 'X')
g.add_edge(2, 'F', 'R')
g.add_edge(5, 'X', 'R')
g.add_edge(9, 'X', 'Z')
g.add_edge(4, 'R', 'Z')
# g.add_edge(10, 3, 1)
# g.add_edge(2, 10, 10)
# g.add_edge(7, 4, 1)


# g.show()
# print()
# print('eliminado', g.delete_edge(4, 3))
# print()
# g.show()

# print()
# print(g.delete_vertex(1))
# print()

# g.amplitude_show('A')

# print()

# g.amplitude_show('C')


# Guarda en exist_path el resultado de g.exist_path con los argumentos indicados.
exist_path = g.exist_path('T', 'C')

# Ejecuta esta rama cuando se cumple: exist_path.
if exist_path:
    # Guarda en paths los resultados de distancia y predecesor calculados por Dijkstra.
    paths = g.dijkstra('T')

    # Guarda en destination 'Z'.
    destination = 'Z'

    # Guarda en peso_total None, que indica ausencia de dato o de nodo.
    peso_total = None

    # Inicializa camino_completo como lista vacía para acumular elementos.
    # Guarda en camino_completo una lista vacía.
    camino_completo = []

    # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
    # Repite el bloque mientras se cumpla paths.size() > 0.
    while paths.size() > 0:
        # Guarda en value el elemento retirado de paths desde la posición indicada o, sin índice, desde
        # el final.
        value = paths.pop()
        # Ejecuta esta rama cuando se cumple: value[0] == destination.
        if value[0] == destination:
            # Si peso_total no existe, aplica el caso vacío o el final de esta búsqueda.
            if peso_total is None:
                # Guarda en peso_total el dato de value ubicado en la posición o clave 1.
                peso_total = value[1]
            # Agrega value[0] al final de camino_completo.
            camino_completo.append(value[0])
            # Guarda en destination el dato de value ubicado en la posición o clave 2.
            destination = value[2]
    camino_completo.reverse()
    print(f'el camino mas corto es: {"-".join(camino_completo)} con un costo de {peso_total}')

print()
# Guarda en min_tree el bosque de expansión mínima calculado con Kruskal.
min_tree = g.kruskal('T')

print(min_tree)
# Guarda en peso_total 0.
peso_total = 0
# Recorre min_tree.split(';'); en cada vuelta guarda el elemento en edge.
# Recorre min_tree.split(';'); en cada vuelta edge recibe el elemento correspondiente.
for edge in min_tree.split(';'):
    # Desempaqueta el resultado en origin, destination, weight, respetando ese mismo orden.
    origin, destination, weight = edge.split('-')
    print(f'origin {origin} destination {destination}')
    # Suma int(weight) en peso_total para acumular el resultado.
    peso_total += int(weight)
print(f'peso total: {peso_total}')
