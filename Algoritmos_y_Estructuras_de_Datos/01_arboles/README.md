# Árboles

Los archivos de estructuras conservan sus nombres para mantener los imports locales. Ejecutá los ejercicios como archivos de Python.

## [arbol.py](arbol.py)

Árbol binario de búsqueda (ABB).

Define nodos, inserción, búsqueda, recorridos y eliminación. Las claves menores van a la izquierda; las mayores o iguales, a la derecha.

Origen: `codigo/arbol/arbol.py`.

## [arbol_avl.py](arbol_avl.py)

Árbol AVL: ABB con alturas y rotaciones.

Agrega balanceo al insertar y búsqueda por prefijo. La eliminación tiene limitaciones de balanceo indicadas junto al método.

Origen: `codigo/arbol/arbol_avl.py`.

## [cola.py](cola.py)

Cola FIFO auxiliar de los árboles.

Guarda los nodos pendientes para recorrer el árbol por niveles.

Origen: `codigo/arbol/cola.py`.

## [ejercicio_01_recorridos_y_conteos.py](ejercicio_01_recorridos_y_conteos.py)

Recorridos y estadísticas de un ABB con datos aleatorios.

Inserta 1000 enteros; muestra recorridos; busca y elimina claves; calcula alturas; cuenta pares e impares. La búsqueda usada como conteo no cuenta repeticiones.

Origen: `codigo/arbol/arbol_1.py`.

## [ejercicio_02_expresiones.py](ejercicio_02_expresiones.py)

Árbol de expresión a partir de notación posfija.

La pila reúne operandos y operadores; un recorrido posorden reconstruye la expresión y la recursión permite evaluarla. El acceso original al nodo privado impide ejecutar el ejemplo completo.

Origen: `codigo/arbol/arbol_2.py`.

## [ejercicio_10_niveles.py](ejercicio_10_niveles.py)

Cantidad de nodos y completitud de un nivel.

Cuenta nodos a una profundidad dada y los compara con 2 ** nivel. La raíz se considera nivel 0; se supone un nivel entero no negativo.

Origen: `codigo/arbol/arbol_10.py`.

## [ejercicio_11_nodos_hojas_y_altura.py](ejercicio_11_nodos_hojas_y_altura.py)

Análisis iterativo de un árbol binario.

Usa listas como pilas para contar nodos y hojas, mostrar hojas, hallar el padre de una clave y medir la altura en cantidad de nodos.

Origen: `codigo/arbol/arbol_11.py`.

## [ejercicio_13_decisiones_superheroes.py](ejercicio_13_decisiones_superheroes.py)

Árbol de decisiones para asignar un superhéroe.

Representa cada nodo mediante [pregunta o nombre, rama sí, rama no]. Es interactivo; la lógica original no detecta correctamente las hojas.

Origen: `codigo/arbol/arbol_13.py`.

## [ejercicio_23_criaturas_mitologicas.py](ejercicio_23_criaturas_mitologicas.py)

Catálogo de criaturas mitológicas en un ABB.

Guarda nombres como claves y diccionarios como datos asociados; consulta, modifica, elimina y lista criaturas. Hay limitaciones al renombrar claves y al eliminar nodos con dos hijos.

Origen: `codigo/arbol/arbol_23.py`.

## [ejercicio_24_huffman.py](ejercicio_24_huffman.py)

Construcción de un árbol de Huffman.

Cuenta caracteres, une las dos frecuencias mínimas mediante heapq y genera códigos binarios. Muestra códigos; no implementa compresión de archivos ni decodificación.

Origen: `codigo/arbol/arbol_24.py`.

## [parcial_catalogo_pokemon.py](parcial_catalogo_pokemon.py)

Catálogo Pokémon con índices AVL.

Crea índices por nombre, número y tipo. Busca por prefijo; varias consultas posteriores trabajan directamente sobre el diccionario, no sobre los árboles.

Origen: `codigo/arbol/parcial_arbol.py`.


## Incorporaciones de EllianaDuarte11

Se agregó el [árbol MCU y las variantes de criaturas y Pokémon](aporte_elliana/README.md), con comentarios, archivos auxiliares y guías de ejecución. La [comparación con el material previo](../00_documentacion/APORTE_ELLIANA.md) distingue temas nuevos de versiones alternativas.
