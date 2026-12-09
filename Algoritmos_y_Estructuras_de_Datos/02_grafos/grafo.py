# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Grafo ponderado con listas de adyacencia.
# Origen: codigo/grafo/grafo.py
#
# Objetivo: Incluye altas, bajas, recorridos, existencia de caminos, Dijkstra y Kruskal. Cada
# vértice es un diccionario con value, aristas y visitado.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

from cola import Queue
from heap import HeapMin
from pila import Stack

# Representa vértices y sus vecinos mediante listas de adyacencia, con pesos en cada conexión.
class Graph:

    # Inicializa el grafo vacío; dirigido=False crea conexiones en ambos sentidos. elements guarda
    # los vértices.
    def __init__(self, dirigido=False):
        self.dirigido = dirigido
        self.elements = []  
        self.aristas = []  

    # Agrega un vértice con su lista de aristas. Hay dos definiciones originales: Python usa la
    # última, que admite duplicados e ignora other_value.
    def insert_vertice(self, value):
        
        if value not in [element['value'] for element in self.elements]:
            self.elements.append({'value': value, 'aristas': []})

    # Conecta dos vértices existentes con un peso y, si el grafo no es dirigido, agrega la conexión
    # inversa. Prevalece la última definición.
    def insert_arista(self, origen, destino, peso):
        self.aristas.append({'origen': origen, 'destino': destino, 'peso': peso})
        
        for nodo in self.elements:
            if nodo['value'] == origen:
                nodo['aristas'].append({'value': destino, 'peso': peso})
                break
        if not self.dirigido:
            for nodo in self.elements:
                if nodo['value'] == destino:
                    nodo['aristas'].append({'value': origen, 'peso': peso})
    
    # Imprime cada vértice y su lista de destinos con pesos. No devuelve una representación del
    # grafo.
    def show_graph(self):
        print()
        print("nodos")
        for index, nodo in enumerate(self.elements):
            print(nodo['value'])
            print(f"    aristas")
            for second_index, second_element in enumerate(nodo['aristas']):
                print(f'    destino {second_element['value']} peso: {second_element['peso']}')
        print()

    # Busca linealmente un vértice por value y devuelve su índice (puede ser 0), o None si está
    # ausente.
    def search(self, value):
        for index, element in enumerate(self.elements):
            if element['value'] == value:
                return index

    # Devuelve (índice_del_vértice, índice_de_arista) si existe la conexión hacia value; si no,
    # devuelve None implícitamente.
    def search_arista(self, vertice_value, value):
        pos_origen = self.search(vertice_value)
        if pos_origen is not None:
            for index, element in enumerate(self.elements[pos_origen]['aristas']):
                if element['value'] == value:
                    return pos_origen, index

    # Agrega un vértice con su lista de aristas. Hay dos definiciones originales: Python usa la
    # última, que admite duplicados e ignora other_value.
    def insert_vertice(self, value, other_value=None):
        nodo = {
        'value': value,
        'aristas': [],
        'visitado': False,
        }
        self.elements.append(nodo)

    # Conecta dos vértices existentes con un peso y, si el grafo no es dirigido, agrega la conexión
    # inversa. Prevalece la última definición.
    def insert_arista(self, origen, destino, peso):
        pos_origen = self.search(origen)
        pos_destino = self.search(destino)
        if pos_origen is not None and pos_destino is not None:
            # print(origen, destino)
            arista = {
                'value': destino,
                'peso': peso
            }
            self.elements[pos_origen]['aristas'].append(arista)
            if not self.dirigido:
                arista = {
                    'value': origen,
                    'peso': peso
                }
                self.elements[pos_destino]['aristas'].append(arista)

    
    # Elimina una conexión y su inversa en grafos no dirigidos. Devuelve la arista retirada o None
    # si no existe.
    def delete_arista(self, origen, destino):
        result = self.search_arista(origen, destino)
        if result:
            pos_vertice, pos_arista = result
            value = self.elements[pos_vertice]['aristas'].pop(pos_arista)
            if not self.dirigido:
                result = self.search_arista(destino, origen)
                if result:
                    pos_vertice, pos_arista = result
                    self.elements[pos_vertice]['aristas'].pop(pos_arista)
            return value
    
    # Quita el vértice y elimina conexiones entrantes desde los demás. Devuelve el diccionario
    # eliminado o None.
    def delete_vertice(self, value):
        pos_vertice = self.search(value)
        if pos_vertice is not None:
            delete_value = self.elements.pop(pos_vertice)
            for nodo in self.elements:
                self.delete_arista(nodo['value'], value)
            return delete_value
    
    # Pone visitado=False en todos los vértices para que un recorrido anterior no afecte al
    # siguiente.
    def mark_as_not_visited(self):
        for nodo in self.elements:
            nodo['visitado'] = False

    # Imprime un recorrido en profundidad (DFS) desde origin, usando recursión y marcas para evitar
    # ciclos.
    def deep_show(self, origin):
        # Marca y muestra el vértice actual antes de visitar recursivamente sus adyacentes aún no
        # visitados.
        def __deep_show(graph, origin):
            pos_vertice = graph.search(origin)
            if pos_vertice is not None:
                if not graph.elements[pos_vertice]['visitado']:
                    graph.elements[pos_vertice]['visitado'] = True
                    print(graph.elements[pos_vertice]['value'])
                    adyacentes = graph.elements[pos_vertice]['aristas']
                    for adyacente in adyacentes:
                        __deep_show(graph, adyacente['value'])
        
        self.mark_as_not_visited()
        __deep_show(self, origin)

    # Imprime un recorrido en amplitud (BFS) con cola. La marca se hace al retirar y puede imprimir
    # duplicados en ciertos grafos.
    def amplitude_show(self, origin):
        self.mark_as_not_visited()
        cola = Queue()
        pos_vertice = self.search(origin)
        if pos_vertice is not None:
            if not self.elements[pos_vertice]['visitado']:
                cola.arrive(self.elements[pos_vertice])
                while cola.size() > 0:
                    nodo = cola.attention()
                    nodo['visitado'] = True
                    print(nodo['value'])
                    adyacentes = nodo['aristas']
                    for adyacente in adyacentes:
                        pos_adyaecnte = self.search(adyacente['value'])
                        if not self.elements[pos_adyaecnte]['visitado']:
                            # OBSERVACIÓN: al marcar recién al retirar, un vecino puede encolarse
                            # más de una vez antes de ser atendido.
                            cola.arrive(self.elements[pos_adyaecnte])
    
    # Devuelve True si se puede alcanzar destino desde origen; reinicia marcas y realiza una
    # búsqueda en profundidad.
    def exist_path(self, origen, destino):
        # Explora adyacentes sin revisitar vértices y corta la búsqueda al encontrar el destino.
        def __exist_path(graph, origin, destino):
            result = False
            pos_vertice = graph.search(origin)
            if pos_vertice is not None:
                if not graph.elements[pos_vertice]['visitado']:
                    graph.elements[pos_vertice]['visitado'] = True
                    if graph.elements[pos_vertice]['value'] == destino:
                        return True
                    else:
                        adyacentes = graph.elements[pos_vertice]['aristas']
                        for adyacente in adyacentes:
                            result = __exist_path(graph, adyacente['value'], destino)
                            if result:
                                break
            return result
        
        self.mark_as_not_visited()
        result = __exist_path(self, origen, destino)
        return result

    # Devuelve una Stack con entradas [distancia, [nombre, nodo, predecesor]]. Usa prioridades
    # mínimas; requiere pesos no negativos.
    def dijkstra(self, origen):
        from math import inf
        no_visitados = HeapMin()
        camino = Stack()
        for nodo in self.elements:
            # La fuente empieza a distancia 0 y los demás a infinito hasta descubrir una ruta.
            distancia = 0 if nodo['value'] == origen else inf
            # La prioridad es la distancia tentativa; el dato conserva nombre del vértice, su
            # diccionario y el predecesor.
            no_visitados.arrive([nodo['value'], nodo, None], distancia)
        while len(no_visitados.elements) > 0:
            # Se fija el vértice pendiente de menor distancia; con pesos no negativos ya no puede
            # mejorar por otra ruta.
            node = no_visitados.atention()
            costo_nodo_actual = node[0]
            camino.push(node)
            adjacentes = node[1][1]['aristas']
            # print(costo_nodo_actual, adjacentes)
            for adjacente in adjacentes:
                pos = no_visitados.search(adjacente['value'])
                if pos is not None:
                    if costo_nodo_actual + adjacente['peso'] < no_visitados.elements[pos][0]:
                        # Se guarda el predecesor para poder reconstruir el camino al finalizar
                        # Dijkstra.
                        no_visitados.elements[pos][1][2] = node[1][0]
                        # Relajación: una ruta más barata sustituye la distancia anterior y reordena
                        # la cola de prioridad.
                        no_visitados.change_proirity(pos, costo_nodo_actual + adjacente['peso'])
        return camino

    # Devuelve un bosque mínimo como lista de cadenas origen-destino-peso separadas por punto y
    # coma. El parámetro origen no filtra componentes.
    def kruskal(self, origen):
        # Busca el componente que contiene el nombre y devuelve su índice. Usa pertenencia de
        # subcadenas; puede confundir nombres solapados.
        def buscar_en_bosque(bosque, buscado):
            for index, arbol in enumerate(bosque):
                # print(buscado, arbol)
                # LIMITACIÓN: esto busca subcadenas dentro de un texto; un nombre contenido en otro
                # puede asociarse al componente incorrecto.
                if buscado in arbol:
                    return index

        # Cada vértice empieza como componente separado; Kruskal une componentes con aristas de
        # costo creciente y evita ciclos.
        bosque = []
        aristas = HeapMin()
        for nodo in self.elements:
            bosque.append(nodo['value'])
            adjacentes = nodo['aristas']
            for adjacente in adjacentes:
                aristas.arrive([nodo['value'], adjacente['value']], adjacente['peso'])

        # print(aristas.elements)
        while len(bosque) > 1 and len(aristas.elements) > 0:
            arista = aristas.atention()
            # print(bosque)
            # print(arista[1][0], arista[1][1])
            # print(arista)
            origen = buscar_en_bosque(bosque, arista[1][0])
            destino = buscar_en_bosque(bosque, arista[1][1])
            # print(origen, destino)
            if origen is not None and destino is not None:
                # Solo se acepta una arista si conecta componentes diferentes; unir vértices de la
                # misma componente formaría un ciclo.
                if origen != destino:
                    if origen > destino:
                        vertice_ori = bosque.pop(origen)
                        vertice_des = bosque.pop(destino)
                    else:
                        vertice_des = bosque.pop(destino)
                        vertice_ori = bosque.pop(origen)

                    if '-' not in vertice_ori and '-' not in vertice_des:
                        bosque.append(f'{vertice_ori}-{vertice_des}-{arista[0]}')
                    elif '-' not in vertice_des:
                        bosque.append(vertice_ori+';'+f'{arista[1][0]}-{vertice_des}-{arista[0]}')
                    elif '-' not in vertice_ori:
                        bosque.append(vertice_des+';'+f'{vertice_ori}-{arista[1][1]}-{arista[0]}')
                    else:
                        bosque.append(vertice_ori+';'+vertice_des+';'+f'{arista[1][0]}-{arista[1][1]}-{arista[0]}')
        return bosque

    
    # Devuelve (máximo_peso, (personaje_1, personaje_2)) recorriendo todas las adyacencias. Parte de
    # un máximo de 0.
    def max_episodios_compartidos(self):
            max_peso = 0
            personajes = ("", "")
            for nodo in self.elements:
                for arista in nodo['aristas']:
                    if arista['peso'] > max_peso:
                        max_peso = arista['peso']
                        personajes = (nodo['value'], arista['value'])
            return max_peso, personajes
