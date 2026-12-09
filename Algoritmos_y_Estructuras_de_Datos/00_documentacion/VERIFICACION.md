# Verificación de la edición comentada

Verificado con Python 3.14.0. Se compilaron los 22 archivos y se documentaron 176 funciones/métodos, incluidos auxiliares internos.

Se comparó la estructura sintáctica de cada archivo con su original: son idénticas al ignorar comentarios y números de línea. Esto comprueba que los comentarios y los nuevos nombres de ejercicios no cambiaron las instrucciones ejecutables.

También se ejecutaron los 13 ejercicios, cada uno en un proceso separado, tanto en la versión original como en la comentada. Se usó semilla aleatoria 2026 y PYTHONHASHSEED=0 y, para el árbol de decisiones, respuestas `no`. Se compararon salidas y excepciones; solo se normalizaron direcciones de memoria de objetos.

## Resultados de ejecución

- `01_arboles/ejercicio_01_recorridos_y_conteos.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicio_02_expresiones.py`: AttributeError: 'ExpressionTree' object has no attribute '_ExpressionTree__Node'. Coincide con el original.
- `01_arboles/ejercicio_10_niveles.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicio_11_nodos_hojas_y_altura.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicio_13_decisiones_superheroes.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicio_23_criaturas_mitologicas.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/ejercicio_24_huffman.py`: Finaliza sin excepción. Coincide con el original.
- `01_arboles/parcial_catalogo_pokemon.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejemplo_recorridos_y_kruskal.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejercicio_14_red_de_casa.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/ejercicio_15_maravillas.py`: Finaliza sin excepción. Coincide con el original.
- `02_grafos/parcial_star_wars.py`: Finaliza sin excepción. Coincide con el original.
- `03_heaps/ejercicio_05_prioridad_pedidos.py`: Finaliza sin excepción. Coincide con el original.

Finalizar sin excepción no demuestra que la respuesta sea correcta: el árbol de decisiones, por ejemplo, termina sin asignar héroe. Las observaciones de la guía explican las limitaciones detectadas por lectura del código. No se probaron exhaustivamente todas las ramas ni todas las entradas posibles.
