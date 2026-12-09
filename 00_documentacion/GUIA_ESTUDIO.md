# Guía para estudiar y explicar el código

## 1. Cómo leer cada archivo

La cabecera explica el objetivo y señala el archivo de origen. Antes de cada clase o función hay comentarios que describen su responsabilidad, los datos que usa y lo que devuelve o modifica. Los comentarios dentro del cuerpo explican los pasos que conviene poder justificar al profesor.

Distinguí **imprimir** de **devolver**: `print` muestra información; `return` entrega un resultado que otra función puede usar. Por ejemplo, `inorden()` imprime las claves, mientras que `search()` devuelve un nodo o `None`.

En los ejercicios se usan nombres en español e inglés. `root` significa raíz; `left` y `right`, hijos izquierdo y derecho; `value`, clave; `other_value`, información asociada; `height`, altura. Se conservaron estos nombres para que coincidan con el material original.

## 2. Pilas y colas

La **pila** sigue LIFO: el último elemento que entra es el primero que sale. `push` agrega, `pop` retira y `on_top` consulta sin retirar. El código usa una lista y trabaja sobre su final.

La **cola** sigue FIFO: el primero que entra es el primero que sale. `arrive` agrega al final y `attention` retira del principio. Sirve para procesar niveles de un árbol o capas de un grafo. En esta implementación retirar con `pop(0)` cuesta O(n), porque Python desplaza los elementos restantes.

En `04_nodos_hojas_y_altura.py` las listas también funcionan como pilas, aunque no se use la clase `Stack`. Algunas entradas son tuplas: `(nodo, padre)` conserva quién llegó al nodo; `(nodo, altura)` conserva la longitud del camino recorrido.

## 3. Árbol binario de búsqueda

Leé primero `01_arboles/estructuras/arbol_binario.py`. Cada nodo almacena una clave y hasta dos hijos. Una clave menor se inserta a la izquierda; una mayor o igual, a la derecha. `root=None` representa un árbol vacío.

La inserción y la búsqueda comparan la clave actual y eligen una rama. Las funciones internas `__insert` y `__search` son recursivas: resuelven un problema más pequeño sobre un hijo. El **caso base** es llegar a `None`, o encontrar la clave en una búsqueda.

Con claves 10, 5 y 15, la raíz es 10, el hijo izquierdo es 5 y el derecho es 15. Sus recorridos convencionales son:

- **Preorden:** raíz, izquierda, derecha → 10, 5, 15.
- **Inorden:** izquierda, raíz, derecha → 5, 10, 15.
- **Posorden:** izquierda, derecha, raíz → 5, 15, 10.
- **Por niveles:** desde la raíz, de izquierda a derecha → 10, 5, 15.

El método original llamado `postorden` en las estructuras ABB y AVL hace **derecha, raíz, izquierda**, por lo que da 15, 10, 5: es inorden inverso. En cambio, la función independiente del ejercicio de expresiones sí usa posorden convencional.

Para eliminar hay tres casos: una hoja se reemplaza por `None`; un nodo con un hijo se reemplaza por ese hijo; un nodo con dos hijos se reemplaza por el mayor del subárbol izquierdo, llamado **predecesor inorden**. Además de copiar la clave hay que conservar correctamente los datos asociados; revisá la observación del ABB sobre este punto.

La búsqueda, inserción y eliminación dependen de la altura h: O(h). Un ABB puede degenerar en una cadena y llegar a O(n). Recorrer todos los nodos cuesta O(n); la recursión usa espacio O(h).

## 4. Altura, nivel y AVL

El **nivel o profundidad** se mide desde la raíz hacia un nodo; aquí la raíz está en nivel 0. La **altura** mide el camino más largo desde un nodo hasta una hoja. Son conceptos diferentes.

`arbol_binario.py` cuenta la altura en nodos: vacío=0, hoja=1. `arbol_avl.py` cuenta en aristas: vacío=-1, hoja=0. Ambas convenciones son válidas si se usan de forma consistente. En el recorrido por niveles del AVL la etiqueta original `nivel` imprime la altura guardada, no la profundidad.

El AVL intenta mantener para cada nodo una diferencia de alturas entre -1 y 1. Si al insertar aparece una diferencia de 2, aplica una rotación:

- Una rotación simple corrige un crecimiento alineado: izquierda-izquierda o derecha-derecha.
- Una rotación doble corrige un zigzag: izquierda-derecha o derecha-izquierda.

Las rotaciones cambian enlaces y preservan el orden de las claves. Luego se recalculan alturas. Un AVL correctamente mantenido permite operaciones O(log n). No atribuyas esa garantía a toda la eliminación de este código: no actualiza todos los ancestros afectados.

El catálogo Pokémon crea tres árboles con distintos criterios. Sin embargo, algunas consultas usan `sorted` o recorren directamente el diccionario. Para explicar una consulta, señalá qué estructura realmente utiliza. La búsqueda “por proximidad” es `startswith`: busca prefijos y distingue mayúsculas, no errores de escritura ni subcadenas en cualquier posición.

## 5. Árboles de expresión y Huffman

La expresión posfija `3 5 + 2 *` significa `(3 + 5) * 2` y debe dar 16. Cada número crea una hoja. Cada operador extrae primero el operando derecho y luego el izquierdo de la pila, y los une bajo un nuevo nodo. El orden es esencial para restar o dividir. El ejercicio original falla al acceder a `__Node`, que es privado de otra clase: comprendé el algoritmo y el motivo del error antes de mostrarlo.

Huffman construye códigos de longitud variable. `Counter` obtiene frecuencias y `heapq` permite extraer las dos menores. Se combinan bajo un padre cuya frecuencia es la suma; se repite hasta quedar un árbol. El recorrido asigna 0 al bajar por la izquierda y 1 por la derecha. Cada carácter se guarda en una hoja, por lo que ningún código completo es prefijo de otro en el caso habitual de varios símbolos.

El programa muestra la tabla de códigos; no guarda un archivo comprimido ni implementa un decodificador. Los casos de texto vacío o de un único carácter distinto necesitan tratamiento adicional.

## 6. Heaps y prioridades

En un **heap máximo** cada padre es mayor o igual que sus hijos; en un **heap mínimo** es menor o igual. Esto asegura el extremo en la raíz, pero no ordena completamente todos los elementos.

Para un elemento en posición i de la lista, su padre está en `(i-1)//2`, el hijo izquierdo en `2*i+1` y el derecho en `2*i+2`. `float` hace subir un elemento; `sink` lo baja por el hijo que corresponde. Insertar y extraer cuestan O(log n). La búsqueda lineal de este código cuesta O(n).

`sort` extrae todas las raíces: devuelve orden descendente en el heap máximo y ascendente en el mínimo, y deja vacío el heap. `heapify` usa flotaciones sucesivas, por lo que esta versión cuesta O(n log n), aunque existe una construcción de heap en O(n).

El ejercicio de pedidos usa entradas `(prioridad, Pedido)` y compara solo prioridades. Los valores 3, 2 y 1 representan alta, media y baja prioridad. Si hay empate no se garantiza orden FIFO. La bitácora conserva los objetos atendidos.

## 7. Grafos, recorridos y optimización

En `grafo_diccionarios.py` cada vértice es un diccionario con `value`, `aristas` y `visitado`. Cada arista de su lista contiene destino y peso. En un grafo no dirigido se almacena la conexión en los dos sentidos.

**DFS**, recorrido en profundidad, usa recursión para avanzar por una rama antes de volver. **BFS**, recorrido en amplitud, usa una cola para avanzar por capas. Las marcas de visita evitan repetir la exploración por ciclos; se reinician antes de cada recorrido. En el BFS original se marca al retirar y pueden aparecer duplicados.

**Dijkstra** calcula distancias mínimas desde una fuente con pesos no negativos. Inicializa la fuente en 0 y el resto en infinito. Extrae el pendiente más cercano y prueba si pasar por él mejora a sus vecinos: eso es **relajar** una arista. También guarda el predecesor para reconstruir rutas. Devuelve una pila de entradas con distancia, nombre, datos y predecesor.

**Kruskal** busca conectar todos los vértices con el menor peso total sin formar ciclos. Considera aristas de menor a mayor y une componentes diferentes. Si el grafo está desconectado obtiene un **bosque** de expansión mínima. En esta implementación el argumento `origen` no selecciona una componente. Se guardan componentes como textos, lo que limita el manejo de nombres que contienen otros nombres o separadores.

En la casa, Kruskal responde “¿cuánto cable necesito para conectar todos los ambientes con costo mínimo?” y Dijkstra responde “¿cuál es la ruta más corta entre estos dos ambientes?”. Son problemas distintos.

Las búsquedas de vértices y de entradas del heap son lineales en este material. Por ello no corresponde trasladar sin más los costos de implementaciones optimizadas de DFS, BFS o Dijkstra a estas clases.

## 8. Cómo preparar la explicación oral

Para cada ejercicio identificá: el problema que modela, los datos de entrada, la estructura elegida, la función que resuelve la consulta y la salida esperada. Mostrá un ejemplo pequeño y explicá cómo cambian los enlaces, la pila, la cola o las prioridades. Cerrá la explicación del ejercicio indicando sus supuestos y las limitaciones reales señaladas en los comentarios.
