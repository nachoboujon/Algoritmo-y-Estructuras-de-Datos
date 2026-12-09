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
# En este archivo hay dos definiciones de insert_vertice y de insert_arista.
# Python usa la última de cada nombre; las anteriores quedan reemplazadas.
#

from cola import Queue
from heap import HeapMin
from pila import Stack

class Graph:

    # Crea una red vacía y guarda si los enlaces tienen un solo sentido o los dos.
    def __init__(self, dirigido=False):
        self.dirigido = dirigido
        self.elements = []
        self.aristas = []

    # DEFINICIÓN REEMPLAZADA: más abajo aparece otra función con este mismo nombre. Python usará esa
    # última; no ejecutará esta al llamar al método.
    def insert_vertice(self, value):

        if value not in [element['value'] for element in self.elements]:
            self.elements.append({'value': value, 'aristas': []})

    # DEFINICIÓN REEMPLAZADA: más abajo aparece otra función con este mismo nombre. Python usará esa
    # última; no ejecutará esta al llamar al método.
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

    # Muestra cada punto de la red y debajo sus vecinos con el costo de cada conexión.
    def show_graph(self):
        print()
        print("nodos")
        for index, nodo in enumerate(self.elements):
            print(nodo['value'])
            print(f"    aristas")
            for second_index, second_element in enumerate(nodo['aristas']):
                print(f'    destino {second_element['value']} peso: {second_element['peso']}')
        print()

    # Recibe el nombre de un punto y devuelve en qué posición está guardado. Devuelve None si falta;
    # la posición 0 sí es un resultado válido.
    def search(self, value):
        for index, element in enumerate(self.elements):
            if element['value'] == value:
                return index

    # Recibe un punto y el nombre de un vecino. Devuelve las posiciones necesarias para localizar
    # esa conexión, o None si no existe.
    def search_arista(self, vertice_value, value):
        pos_origen = self.search(vertice_value)
        if pos_origen is not None:
            for index, element in enumerate(self.elements[pos_origen]['aristas']):
                if element['value'] == value:
                    return pos_origen, index

    # Agrega un punto al grafo. La definición efectiva es la última que aparece con este nombre;
    # admite nombres repetidos y no guarda other_value.
    def insert_vertice(self, value, other_value=None):
        nodo = {
        'value': value,
        'aristas': [],
        'visitado': False,
        }
        self.elements.append(nodo)

    # Recibe origen, destino y peso. Si existen los dos puntos, agrega su conexión; si la red es de
    # doble sentido, agrega también la vuelta.
    def insert_arista(self, origen, destino, peso):
        pos_origen = self.search(origen)
        pos_destino = self.search(destino)
        if pos_origen is not None and pos_destino is not None:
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

    # Quita la conexión indicada y, si es de doble sentido, su vuelta. Devuelve el registro quitado
    # cuando existe.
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

    # Quita el punto y elimina las conexiones que llegaban a él. Devuelve su registro para poder
    # saber qué se borró.
    def delete_vertice(self, value):
        pos_vertice = self.search(value)
        if pos_vertice is not None:
            delete_value = self.elements.pop(pos_vertice)
            for nodo in self.elements:
                self.delete_arista(nodo['value'], value)
            return delete_value

    # Borra las marcas del recorrido anterior. Así una consulta nueva no omite puntos que ya habían
    # sido visitados antes.
    def mark_as_not_visited(self):
        for nodo in self.elements:
            nodo['visitado'] = False

    # Recibe el punto inicial y muestra una exploración en profundidad: sigue una rama hasta donde
    # puede antes de volver y probar otra.
    def deep_show(self, origin):
        # Si este punto todavía no fue visitado, lo marca, lo muestra y repite el proceso con sus
        # vecinos.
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

    # Recibe el inicio y visita por capas: primero sus vecinos, después los vecinos de ellos. En la
    # versión de diccionarios puede imprimir repetidos porque marca recién al retirar de la cola.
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
                            cola.arrive(self.elements[pos_adyaecnte])

    # Recibe dos nombres y devuelve True si hay alguna secuencia de conexiones entre ellos. No
    # calcula todavía el camino más barato.
    def exist_path(self, origen, destino):
        # Explora vecinos sin volver por los ya visitados. Se detiene con True en cuanto alcanza el
        # destino.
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

    # Recibe el punto inicial y calcula el costo mínimo hasta los demás. Guarda también por qué
    # punto se llegó, para reconstruir después la ruta. Sólo sirve con pesos no negativos.
    def dijkstra(self, origen):
        from math import inf
        # La cola de prioridad permite probar primero el punto con menor distancia conocida. No es
        # una fila por orden de llegada.
        no_visitados = HeapMin()
        camino = Stack()
        for nodo in self.elements:
            distancia = 0 if nodo['value'] == origen else inf
            no_visitados.arrive([nodo['value'], nodo, None], distancia)
        while len(no_visitados.elements) > 0:
            # Este es el punto pendiente de menor costo. Se guarda su resultado y después se prueban
            # mejoras para sus vecinos.
            node = no_visitados.atention()
            costo_nodo_actual = node[0]
            camino.push(node)
            adjacentes = node[1][1]['aristas']
            for adjacente in adjacentes:
                pos = no_visitados.search(adjacente['value'])
                if pos is not None:
                    if costo_nodo_actual + adjacente['peso'] < no_visitados.elements[pos][0]:
                        no_visitados.elements[pos][1][2] = node[1][0]
                        no_visitados.change_proirity(pos, costo_nodo_actual + adjacente['peso'])
        return camino

    # Elige conexiones baratas que unan grupos distintos y no formen vueltas. Devuelve un árbol o
    # bosque de expansión mínima según esta implementación.
    def kruskal(self, origen):
        # Busca en qué grupo está el punto indicado. OJO: esta versión compara dentro de textos;
        # nombres como A y AA podrían confundirse.
        def buscar_en_bosque(bosque, buscado):
            for index, arbol in enumerate(bosque):
                if buscado in arbol:
                    return index

        # Cada punto empieza separado. Al aceptar una conexión, se unen dos grupos; las conexiones
        # que unan un grupo consigo mismo se descartan.
        bosque = []
        aristas = HeapMin()
        for nodo in self.elements:
            bosque.append(nodo['value'])
            adjacentes = nodo['aristas']
            for adjacente in adjacentes:
                aristas.arrive([nodo['value'], adjacente['value']], adjacente['peso'])

        while len(bosque) > 1 and len(aristas.elements) > 0:
            arista = aristas.atention()
            origen = buscar_en_bosque(bosque, arista[1][0])
            destino = buscar_en_bosque(bosque, arista[1][1])
            if origen is not None and destino is not None:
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

    # Revisa cada relación y conserva el mayor peso y sus dos personajes. Devuelve cantidad máxima y
    # pareja encontrada.
    def max_episodios_compartidos(self):
            max_peso = 0
            personajes = ("", "")
            for nodo in self.elements:
                for arista in nodo['aristas']:
                    if arista['peso'] > max_peso:
                        max_peso = arista['peso']
                        personajes = (nodo['value'], arista['value'])
            return max_peso, personajes
