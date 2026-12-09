# Observaciones del código original

Estas observaciones explican problemas presentes en el ZIP recibido. Se agregaron comentarios cerca de las instrucciones relevantes; **no se aplicaron correcciones de lógica**. Las propuestas siguientes sirven para una futura revisión.

## Árboles

1. **`02_expresiones_posfijas.py`: falla al construir el primer nodo.** `self.__Node` dentro de `ExpressionTree` se transforma en `_ExpressionTree__Node`, mientras que el nodo definido en la base tiene otro nombre privado. La ejecución comparativa confirmó `AttributeError`. Para corregirlo conviene definir un nodo de expresión propio o exponer desde la base una forma de crear nodos. También falta validar operadores, cantidad de operandos y expresiones vacías; `isdigit` solo admite aquí enteros no negativos.

2. **`postorden` en ABB y AVL no es posorden.** Hace derecha-raíz-izquierda, es decir, inorden inverso. Se puede renombrar el método o implementar izquierda-derecha-raíz según lo que pida la consigna. La función de expresiones con el mismo nombre sí usa el orden convencional.

3. **Eliminación con dos hijos en `arbol_binario.py`: se pierde la asociación entre clave y datos.** Se copia `replace_node.value` pero no `replace_node.other_value`. Hay que mover ambos campos para que el nuevo nombre conserve su registro correcto.

4. **Eliminación AVL incompleta.** No se recalculan alturas ni se balancean todos los ancestros al volver de las llamadas recursivas; tampoco se mantiene ese balanceo durante toda la extracción del predecesor. Por tanto, una eliminación puede dejar alturas desactualizadas y romper el equilibrio.

5. **El conteo de ocurrencias del ejercicio 01 es una búsqueda.** `tree.search` devuelve un nodo o `None`, no un número. Para contar repeticiones hace falta una función de conteo o guardar multiplicidades. Buscar o eliminar valores aleatorios no asegura que existan.

6. **Árbol de decisiones: falta detectar hojas.** El bucle pregunta incluso cuando ya llegó a un superhéroe, avanza a `None` y termina indicando que no asignó ninguno. La condición posterior que debería mostrar el héroe es inalcanzable. Además se agregaron hijos a dos nodos que antes representaban resultados. La representación usa listas, por lo que no admite las operaciones habituales de la clase AVL importada.

7. **Criaturas: renombrar una clave en su posición puede romper el ABB.** `Ladón` se cambia directamente por `Dragón Ladón`; debería eliminarse y reinsertarse conservando sus datos. El listado anunciado como “criaturas y quienes las derrotaron” solo imprime nombres. El ranking y otros filtros usan listas fijas que no abarcan necesariamente todo el catálogo. `Cierva Cerinea` y `Cierva de Cerinea` aparecen como claves distintas.

8. **Huffman: casos especiales sin resolver.** Un diccionario de frecuencias vacío causa acceso a `heap[0]` sin elementos. Con un único símbolo distinto se genera un código vacío. Para usarlo como codificador real hace falta definir esos casos, codificar el texto y proporcionar decodificación.

9. **Pokémon: la proximidad es un prefijo.** El mensaje dice “contienen” pero la función usa `startswith`. Las consultas por tipo y varios listados recorren el diccionario en vez de los índices AVL. Lycanroc y Tyrantrum no están cargados y se omiten silenciosamente; no hay Pokémon de tipo Acero en los datos de ejemplo.

10. **Altura y nivel usan convenciones diferentes.** El ABB mide altura en nodos y el AVL en aristas. Además `by_level` del AVL etiqueta como nivel la altura guardada del nodo. No es una profundidad desde la raíz.

## Grafos

11. **Métodos duplicados en `Graph`.** `insert_vertice` e `insert_arista` se definen dos veces. Python utiliza la última definición de cada nombre. Esa versión permite vértices repetidos, ignora `other_value` y no mantiene `self.aristas`; los algoritmos consultan las listas de adyacencia de `self.elements`. Al explicar el código hay que seguir esas últimas definiciones.

12. **BFS puede repetir vértices.** Se marca `visitado` al retirar de la cola, y no al encolar; varios vecinos pueden encolar el mismo vértice antes de su primera atención. Una corrección habitual es marcar en el momento de encolar.

13. **Kruskal representa componentes mediante cadenas.** Buscar `buscado in arbol` comprueba subcadenas, no pertenencia exacta de vértices. Nombres como `A` y `AA` podrían confundirse. Además `-` y `;` se usan como separadores; personajes como `C-3PO` muestran por qué ese formato es frágil. Para una solución general conviene usar conjuntos de vértices o unión y búsqueda de conjuntos disjuntos, y devolver aristas estructuradas.

14. **Kruskal no usa el parámetro inicial como filtro.** Las dos llamadas del ejercicio de maravillas calculan el mismo bosque completo, con ambas categorías. Para obtener resultados por categoría habría que separar los grafos o filtrar explícitamente sus componentes. Las distancias están declaradas como ficticias, y el listado mezcla países con una región como África.

15. **Star Wars referencia personajes no cargados.** Finn, Poe Dameron y Obi-Wan Kenobi no se insertan como vértices, por lo que sus aristas se omiten sin aviso. La relación Han Solo/Boba Fett se inserta en ambos sentidos pese a ser no dirigida y queda duplicada. BB-8 termina aislado en los datos efectivamente cargados.

16. **Dijkstra requiere pesos no negativos.** La implementación no comprueba ese requisito y realiza búsquedas lineales en la cola de prioridad. Los ejemplos usan pesos positivos; eso no prueba su comportamiento para cualquier entrada. Un vértice inalcanzable conserva distancia infinita y predecesor `None`.

## Auxiliares y ejecución

17. **Heaps generales: formatos específicos.** `search` espera que el dato asociado sea indexable y que `dato[0]` identifique el elemento. No sirve de forma general para números o cualquier objeto. `change_proirity` conserva el nombre original mal escrito y no valida completamente el índice; un índice negativo pasa la comprobación original.

18. **Operaciones que modifican más de lo aparente.** `heapify` conserva la misma lista recibida, `sort` vacía el heap y `Stack.get_elements` devuelve la lista interna. En la cola `None` se usa tanto para señalar vacío como para un posible dato almacenado; `move_to_end` no reencola ese dato.

19. **Empates de prioridad.** El heap de pedidos compara solo prioridades, pero no garantiza mantener el orden de llegada entre pedidos de la misma prioridad. Los heaps generales comparan listas completas, por lo que ante empate pueden comparar los datos posteriores si son comparables.

20. **Compatibilidad de Python.** Algunas f-strings originales reutilizan comillas dentro de expresiones, sintaxis admitida desde Python 3.12. No se reescribió el código para versiones anteriores. Los imports son locales: ejecutá cada ejercicio como archivo y mantené junto a él sus módulos auxiliares.

La lista reúne hallazgos de lectura y de las ejecuciones realizadas; no constituye una prueba exhaustiva de todos los algoritmos. El detalle de ejecución está en [VERIFICACION.md](VERIFICACION_INICIAL.md).
