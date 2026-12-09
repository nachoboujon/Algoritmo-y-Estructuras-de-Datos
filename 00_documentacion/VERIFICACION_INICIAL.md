# Verificación de la edición comentada

Verificado con Python 3.14.0. Se compilaron los 22 archivos y se documentaron 176 funciones/métodos, incluidos auxiliares internos.

Se comparó la estructura sintáctica de cada archivo con su original: son idénticas al ignorar comentarios y números de línea. Esto comprueba que los comentarios y los nuevos nombres de ejercicios no cambiaron las instrucciones ejecutables.

También se ejecutaron los 13 ejercicios, cada uno en un proceso separado, tanto en la versión original como en la comentada. Se usó semilla aleatoria 2026 y PYTHONHASHSEED=0 y, para el árbol de decisiones, respuestas `no`. Se compararon salidas y excepciones; solo se normalizaron direcciones de memoria de objetos.

## Resultados de ejecución

- `01_arboles/ejercicios/01_recorridos_y_conteos.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicios/02_expresiones_posfijas.py`: AttributeError: 'ExpressionTree' object has no attribute '_ExpressionTree__Node'. Coincide con el original.
- `01_arboles/ejercicios/03_conteo_por_nivel.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicios/04_nodos_hojas_y_altura.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicios/05_decisiones_superheroes.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicios/07_criaturas_abb.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicios/09_huffman.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicios/10_catalogo_pokemon_avl.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejercicios/01_recorridos_y_arbol_minimo.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejercicios/03_cableado_casa_diccionarios.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejercicios/05_maravillas_mundo.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejercicios/06_personajes_star_wars_diccionarios.py`: Finaliza sin excepción. Coincide con el original.
- `03_heaps/ejercicios/01_atencion_pedidos.py`: Finaliza sin excepción. Coincide con el original.

Finalizar sin excepción no demuestra que la respuesta sea correcta: el árbol de decisiones, por ejemplo, termina sin asignar héroe. Las observaciones de la guía explican las limitaciones detectadas por lectura del código. No se probaron exhaustivamente todas las ramas ni todas las entradas posibles.
