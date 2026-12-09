# Redes y caminos con grafos de objetos

Estos ejercicios proceden de [Algoritmos-2026](https://github.com/EllianaDuarte11/Algoritmos-2026). Los ejercicios están en `ejercicios/`, sus módulos en `estructuras/` y los datos externos en `datos/`. Cada ejercicio prepara sus rutas al iniciarse.

La comparación con el material previo, los nombres originales y las reparaciones están en [ORIGEN_Y_VARIANTES.md](../00_documentacion/ORIGEN_Y_VARIANTES.md).

# Grafos

Un grafo relaciona **vértices** por **aristas**. En estos ejercicios es no dirigido: la conexión se guarda en ambos sentidos. Cada arista tiene un peso, que representa metros, costo de red o cantidad de episodios compartidos.

## Algoritmos y archivos comunes

- `grafo_objetos.py` guarda una lista de vértices; cada vértice tiene su lista de aristas. Una marca `visited` evita visitar repetidamente el mismo vértice.
- `lista_ordenada.py` aporta ordenamiento por criterio y búsqueda binaria. La copia original importaba `list_`, que no existe; se corrigió ese nombre.
- `cola_recorridos.py` aporta una cola para amplitud (**BFS**). La profundidad (**DFS**) usa recursividad y avanza por una rama antes de volver.
- `heap_prioridades.py` aporta una cola de prioridad mínima: sale primero el costo más pequeño. `pila_caminos.py` implementa la pila de resultados que necesita el grafo de objetos.
- **Dijkstra** empieza con costo cero en el origen e infinito en el resto. Extrae el vértice de menor costo y mejora las distancias de sus vecinos. Guarda el predecesor para reconstruir el camino. Los pesos incluidos son no negativos.
- **Kruskal** ordena las aristas por peso y une componentes distintos. Evita ciclos y construye un árbol de expansión mínima: conecta los vértices con el menor peso total posible.

Un camino mínimo entre dos puntos y un árbol de expansión mínima responden preguntas diferentes. El árbol optimiza el total para conectar la red; no garantiza el camino más corto entre cada pareja.

## 02_red_informatica.py — red informática

1. `equipos` define nombre y tipo: PC, notebook, servidor, impresora, switch o router.
2. `conexiones` define los extremos y el peso de cada enlace. Los primeros ciclos construyen el grafo.
3. `resolver_b` muestra DFS y BFS desde tres notebooks; `resolver_c` calcula caminos mínimos para imprimir.
4. `camino_mas_corto` mantiene diccionarios `distancia` y `anterior`. Puede insertar varias propuestas para un mismo equipo en el heap; descarta las que ya tienen un costo desactualizado.
5. Invierte la lista de predecesores para presentar el recorrido desde origen a destino. Devuelve `(camino, costo)`.
6. El programa calcula el árbol mínimo, compara las PC para llegar a Guaraní y compara las computadoras conectadas a Switch 1 para llegar a MongoDB.
7. Finalmente mueve la conexión de la impresora a Router 2 y repite los recorridos y consultas para mostrar el efecto del cambio.

## 04_cableado_casa_objetos.py — cableado de una casa

1. `ambientes` define las habitaciones y `conexiones` las distancias en metros.
2. Los ciclos construyen el grafo e imprimen las conexiones por ambiente.
3. `casa.kruskal('cocina')` obtiene las aristas del cableado mínimo. El programa interpreta el texto devuelto y suma los metros.
4. La versión local de Dijkstra obtiene el camino mínimo entre habitación 1 y sala de estar y reconstruye la ruta mediante `anterior`.

Con los datos incluidos, el cableado mínimo suma **45 metros** y el camino solicitado mide **7 metros**, pasando por baño 1.

## 07_personajes_star_wars_objetos.py — personajes

1. `personajes_star_wars.py` aporta nombres y relaciones; el peso es la cantidad de episodios compartidos.
2. `arbol_expansion_minima` implementa Kruskal con componentes como listas y aristas como tuplas/listas. Evita interpretar los guiones de C-3PO, R2-D2 y BB-8 como separadores del resultado.
3. `mostrar_arbol` imprime las aristas y suma sus pesos. `maximo_de_episodios` busca el mayor peso y muestra cada pareja sólo una vez.
4. `camino_mas_corto` usa el Dijkstra de `grafo_objetos.py`: extrae de su pila los vértices y sigue los predecesores para recuperar el recorrido.
5. `personajes_en_todos_los_episodios` identifica personajes con una relación de peso 9. Si dos personajes comparten los nueve episodios, ambos aparecieron en los nueve según estos datos.

Aquí «mínimo» significa menor suma de episodios compartidos. No equivale a encontrar los personajes con relación más fuerte.

## Ejecutar

```powershell
python "./ejercicios/02_red_informatica.py"
python "./ejercicios/04_cableado_casa_objetos.py"
python "./ejercicios/07_personajes_star_wars_objetos.py"
```

Los módulos auxiliares están en `estructuras/` y se localizan automáticamente al ejecutar cada ejercicio.
