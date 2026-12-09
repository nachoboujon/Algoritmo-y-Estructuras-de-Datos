# Reorganización y verificación

Fecha: 9 de diciembre de 2026.

## Organización aplicada

- Los temas se encuentran directamente en la raíz del repositorio, sin un contenedor adicional.
- Cada tema separa `ejercicios`, `estructuras` y, cuando corresponde, `datos`.
- Los nombres distinguen el problema, la estructura y las variantes. No se usan nombres de personas para organizar archivos.
- Cada ejercicio prepara las rutas de sus dependencias para seguir siendo ejecutable como archivo.
- Se conservaron los comentarios, los 37 archivos Python y los 19 ejercicios. No se fusionaron implementaciones incompatibles.
- Se respetaron las eliminaciones locales de los respaldos y del informe anterior; no se volvieron a crear.

## Comprobación de ejecución

Se ejecutaron los 19 programas antes y después, en procesos separados, con la misma semilla aleatoria y respuestas de consola. Se compararon sus salidas (normalizando direcciones de memoria) y sus excepciones. Los 19 coincidieron.

- [01_recorridos_y_conteos.py](../01_arboles/ejercicios/01_recorridos_y_conteos.py): misma salida y sin excepción.
- [02_expresiones_posfijas.py](../01_arboles/ejercicios/02_expresiones_posfijas.py): conserva el AttributeError previo del nodo privado.
- [03_conteo_por_nivel.py](../01_arboles/ejercicios/03_conteo_por_nivel.py): misma salida y sin excepción.
- [04_nodos_hojas_y_altura.py](../01_arboles/ejercicios/04_nodos_hojas_y_altura.py): misma salida y sin excepción.
- [05_decisiones_superheroes.py](../01_arboles/ejercicios/05_decisiones_superheroes.py): misma salida y sin excepción.
- [06_heroes_y_villanos_avl.py](../01_arboles/ejercicios/06_heroes_y_villanos_avl.py): misma salida y sin excepción.
- [07_criaturas_abb.py](../01_arboles/ejercicios/07_criaturas_abb.py): misma salida y sin excepción.
- [08_criaturas_avl.py](../01_arboles/ejercicios/08_criaturas_avl.py): misma salida y sin excepción.
- [09_huffman.py](../01_arboles/ejercicios/09_huffman.py): misma salida y sin excepción.
- [10_catalogo_pokemon_avl.py](../01_arboles/ejercicios/10_catalogo_pokemon_avl.py): misma salida y sin excepción.
- [11_catalogo_pokemon_tipos.py](../01_arboles/ejercicios/11_catalogo_pokemon_tipos.py): misma salida y sin excepción.
- [01_recorridos_y_arbol_minimo.py](../02_grafos/ejercicios/01_recorridos_y_arbol_minimo.py): misma salida y sin excepción.
- [02_red_informatica.py](../02_grafos/ejercicios/02_red_informatica.py): misma salida y sin excepción.
- [03_cableado_casa_diccionarios.py](../02_grafos/ejercicios/03_cableado_casa_diccionarios.py): misma salida y sin excepción.
- [04_cableado_casa_objetos.py](../02_grafos/ejercicios/04_cableado_casa_objetos.py): misma salida y sin excepción.
- [05_maravillas_mundo.py](../02_grafos/ejercicios/05_maravillas_mundo.py): misma salida y sin excepción.
- [06_personajes_star_wars_diccionarios.py](../02_grafos/ejercicios/06_personajes_star_wars_diccionarios.py): misma salida y sin excepción.
- [07_personajes_star_wars_objetos.py](../02_grafos/ejercicios/07_personajes_star_wars_objetos.py): misma salida y sin excepción.
- [01_atencion_pedidos.py](../03_heaps/ejercicios/01_atencion_pedidos.py): misma salida y sin excepción.

La prueba conserva el comportamiento previo; no demuestra que todos los algoritmos sean correctos para cualquier entrada. Las limitaciones del ejercicio de expresiones y del árbol de decisiones permanecen documentadas.

## Mapa de ubicaciones

La primera columna conserva el nombre anterior del archivo; la segunda indica su ubicación actual.

| Nombre anterior | Ubicación actual desde la raíz |
| --- | --- |
| `ejercicio_01_recorridos_y_conteos.py` | [01_arboles/ejercicios/01_recorridos_y_conteos.py](../01_arboles/ejercicios/01_recorridos_y_conteos.py) |
| `ejercicio_02_expresiones.py` | [01_arboles/ejercicios/02_expresiones_posfijas.py](../01_arboles/ejercicios/02_expresiones_posfijas.py) |
| `ejercicio_10_niveles.py` | [01_arboles/ejercicios/03_conteo_por_nivel.py](../01_arboles/ejercicios/03_conteo_por_nivel.py) |
| `ejercicio_11_nodos_hojas_y_altura.py` | [01_arboles/ejercicios/04_nodos_hojas_y_altura.py](../01_arboles/ejercicios/04_nodos_hojas_y_altura.py) |
| `ejercicio_13_decisiones_superheroes.py` | [01_arboles/ejercicios/05_decisiones_superheroes.py](../01_arboles/ejercicios/05_decisiones_superheroes.py) |
| `ejercicio_05_mcu.py` | [01_arboles/ejercicios/06_heroes_y_villanos_avl.py](../01_arboles/ejercicios/06_heroes_y_villanos_avl.py) |
| `ejercicio_23_criaturas_mitologicas.py` | [01_arboles/ejercicios/07_criaturas_abb.py](../01_arboles/ejercicios/07_criaturas_abb.py) |
| `ejercicio_23_criaturas.py` | [01_arboles/ejercicios/08_criaturas_avl.py](../01_arboles/ejercicios/08_criaturas_avl.py) |
| `ejercicio_24_huffman.py` | [01_arboles/ejercicios/09_huffman.py](../01_arboles/ejercicios/09_huffman.py) |
| `parcial_catalogo_pokemon.py` | [01_arboles/ejercicios/10_catalogo_pokemon_avl.py](../01_arboles/ejercicios/10_catalogo_pokemon_avl.py) |
| `ejercicio_01_pokemon.py` | [01_arboles/ejercicios/11_catalogo_pokemon_tipos.py](../01_arboles/ejercicios/11_catalogo_pokemon_tipos.py) |
| `arbol.py` | [01_arboles/estructuras/arbol_binario.py](../01_arboles/estructuras/arbol_binario.py) |
| `arbol_avl.py` | [01_arboles/estructuras/arbol_avl.py](../01_arboles/estructuras/arbol_avl.py) |
| `cola.py` | [01_arboles/estructuras/cola.py](../01_arboles/estructuras/cola.py) |
| `tree.py` | [01_arboles/estructuras/arbol_avl_catalogos.py](../01_arboles/estructuras/arbol_avl_catalogos.py) |
| `arbol_base.py` | [01_arboles/estructuras/arbol_catalogo_base.py](../01_arboles/estructuras/arbol_catalogo_base.py) |
| `queue_.py` | [01_arboles/estructuras/cola_recorridos.py](../01_arboles/estructuras/cola_recorridos.py) |
| `pokemon.json` | [01_arboles/datos/catalogo_pokemon.py](../01_arboles/datos/catalogo_pokemon.py) |
| `ejemplo_recorridos_y_kruskal.py` | [02_grafos/ejercicios/01_recorridos_y_arbol_minimo.py](../02_grafos/ejercicios/01_recorridos_y_arbol_minimo.py) |
| `ejercicio_05_red_informatica.py` | [02_grafos/ejercicios/02_red_informatica.py](../02_grafos/ejercicios/02_red_informatica.py) |
| `ejercicio_14_red_de_casa.py` | [02_grafos/ejercicios/03_cableado_casa_diccionarios.py](../02_grafos/ejercicios/03_cableado_casa_diccionarios.py) |
| `ejercicio_14_casa.py` | [02_grafos/ejercicios/04_cableado_casa_objetos.py](../02_grafos/ejercicios/04_cableado_casa_objetos.py) |
| `ejercicio_15_maravillas.py` | [02_grafos/ejercicios/05_maravillas_mundo.py](../02_grafos/ejercicios/05_maravillas_mundo.py) |
| `parcial_star_wars.py` | [02_grafos/ejercicios/06_personajes_star_wars_diccionarios.py](../02_grafos/ejercicios/06_personajes_star_wars_diccionarios.py) |
| `ejercicio_02_starwars.py` | [02_grafos/ejercicios/07_personajes_star_wars_objetos.py](../02_grafos/ejercicios/07_personajes_star_wars_objetos.py) |
| `grafo.py` | [02_grafos/estructuras/grafo_diccionarios.py](../02_grafos/estructuras/grafo_diccionarios.py) |
| `cola.py` | [02_grafos/estructuras/cola.py](../02_grafos/estructuras/cola.py) |
| `pila.py` | [02_grafos/estructuras/pila.py](../02_grafos/estructuras/pila.py) |
| `heap.py` | [02_grafos/estructuras/heap.py](../02_grafos/estructuras/heap.py) |
| `graph.py` | [02_grafos/estructuras/grafo_objetos.py](../02_grafos/estructuras/grafo_objetos.py) |
| `heap.py` | [02_grafos/estructuras/heap_prioridades.py](../02_grafos/estructuras/heap_prioridades.py) |
| `list.py` | [02_grafos/estructuras/lista_ordenada.py](../02_grafos/estructuras/lista_ordenada.py) |
| `queue_.py` | [02_grafos/estructuras/cola_recorridos.py](../02_grafos/estructuras/cola_recorridos.py) |
| `stack.py` | [02_grafos/estructuras/pila_caminos.py](../02_grafos/estructuras/pila_caminos.py) |
| `starwars_data.py` | [02_grafos/datos/personajes_star_wars.py](../02_grafos/datos/personajes_star_wars.py) |
| `heap.py` | [03_heaps/estructuras/heap.py](../03_heaps/estructuras/heap.py) |
| `HeapMax.py` | [03_heaps/estructuras/heap_pedidos.py](../03_heaps/estructuras/heap_pedidos.py) |
| `ejercicio_05_prioridad_pedidos.py` | [03_heaps/ejercicios/01_atencion_pedidos.py](../03_heaps/ejercicios/01_atencion_pedidos.py) |
| `Documentación de versiones` | [00_documentacion/ORIGEN_Y_VARIANTES.md](../00_documentacion/ORIGEN_Y_VARIANTES.md) |
| `Documentación de versiones` | [00_documentacion/PROCEDENCIA_CATALOGOS_Y_REDES.json](../00_documentacion/PROCEDENCIA_CATALOGOS_Y_REDES.json) |
| `GUIA_DE_ESTUDIO.md` | [00_documentacion/GUIA_ESTUDIO.md](../00_documentacion/GUIA_ESTUDIO.md) |
| `OBSERVACIONES_DEL_CODIGO.md` | [00_documentacion/LIMITACIONES_CONOCIDAS.md](../00_documentacion/LIMITACIONES_CONOCIDAS.md) |
| `VERIFICACION.md` | [00_documentacion/VERIFICACION_INICIAL.md](../00_documentacion/VERIFICACION_INICIAL.md) |
| `README.md` | [README.md](../README.md) |
| `.gitignore` | [.gitignore](../.gitignore) |
| `README.md` | [01_arboles/README.md](../01_arboles/README.md) |
| `README.md` | [02_grafos/README.md](../02_grafos/README.md) |
| `README.md` | [03_heaps/README.md](../03_heaps/README.md) |
| `README.md` | [01_arboles/GUIA_CATALOGOS.md](../01_arboles/GUIA_CATALOGOS.md) |
| `README.md` | [02_grafos/GUIA_REDES_Y_CAMINOS.md](../02_grafos/GUIA_REDES_Y_CAMINOS.md) |

## Actualización del catálogo Pokémon

Se sustituyó el archivo de datos JSON por `01_arboles/datos/catalogo_pokemon.py` y se renombró el ejercicio a `11_catalogo_pokemon_tipos.py`. Los 127 registros se conservaron sin cambios y la salida completa antes/después coincide.

## Comentarios para leer los ejercicios

Se reescribieron los comentarios de los 38 archivos Python: objetivo, datos, pasos y ejemplo en los 19 ejercicios; propósito de operaciones en sus estructuras auxiliares; significado de los campos en los datos. Se quitaron comentarios repetidos o que sólo traducían la instrucción. Se verificó que los 38 árboles sintácticos (AST) fueran idénticos a los de antes, ignorando comentarios y posiciones de línea, y que todos los archivos compilaran. Esta edición cambia explicaciones, no las instrucciones ejecutables ni sus errores previos.
