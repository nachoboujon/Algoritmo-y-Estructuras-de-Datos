# Grafos

Los archivos de estructuras conservan sus nombres para mantener los imports locales. Ejecutá los ejercicios como archivos de Python.

## [grafo.py](grafo.py)

Grafo ponderado con listas de adyacencia.

Incluye altas, bajas, recorridos, existencia de caminos, Dijkstra y Kruskal. Cada vértice es un diccionario con value, aristas y visitado.

Origen: `codigo/grafo/grafo.py`.

## [cola.py](cola.py)

Cola FIFO auxiliar de grafos.

Se usa para guardar los vértices pendientes en el recorrido en amplitud.

Origen: `codigo/grafo/cola.py`.

## [pila.py](pila.py)

Pila LIFO auxiliar de grafos.

Almacena resultados de Dijkstra y permite extraerlos en orden inverso al de inserción.

Origen: `codigo/grafo/pila.py`.

## [heap.py](heap.py)

Heaps máximo y mínimo auxiliares de grafos.

Dijkstra y Kruskal usan HeapMin como cola de prioridad. Se conserva una copia local para que los imports originales funcionen.

Origen: `codigo/grafo/heap.py`.

## [ejemplo_recorridos_y_kruskal.py](ejemplo_recorridos_y_kruskal.py)

Ejemplo introductorio de un grafo con letras.

Carga cinco vértices y ocho aristas; muestra el grafo y el bosque de expansión mínima. Conserva ejemplos comentados de otras operaciones.

Origen: `codigo/grafo/prueba_grafo.py`.

## [ejercicio_14_red_de_casa.py](ejercicio_14_red_de_casa.py)

Red de cableado entre ambientes de una casa.

Modela ambientes y distancias; usa Kruskal para minimizar el cable total y Dijkstra para una ruta mínima entre dos ambientes.

Origen: `codigo/grafo/grafo_14.py`.

## [ejercicio_15_maravillas.py](ejercicio_15_maravillas.py)

Grafo de maravillas arquitectónicas y naturales.

Carga dos componentes y distancias ficticias; obtiene un bosque mínimo y compara países mediante conjuntos y contadores.

Origen: `codigo/grafo/grado_15.py`.

## [parcial_star_wars.py](parcial_star_wars.py)

Grafo de personajes y episodios compartidos.

Relaciona personajes con pesos de episodios; consulta el bosque mínimo, presencia de Yoda y la arista de mayor peso. Algunas aristas originales se omiten por falta de vértices.

Origen: `codigo/grafo/grafo_parcial.py`.


## Incorporaciones de EllianaDuarte11

Se agregó la [red informática y las variantes de casa y Star Wars](aporte_elliana/README.md), con comentarios, archivos auxiliares y guías de ejecución. La [comparación con el material previo](../00_documentacion/APORTE_ELLIANA.md) distingue temas nuevos de versiones alternativas.
