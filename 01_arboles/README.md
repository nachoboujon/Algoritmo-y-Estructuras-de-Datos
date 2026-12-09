# Árboles

## Ejercicios

Ejecutá los archivos de `ejercicios/`. El prefijo numérico indica un orden de lectura sugerido.

- [01_recorridos_y_conteos.py](ejercicios/01_recorridos_y_conteos.py): Recorridos, búsquedas y conteos con números aleatorios.
- [02_expresiones_posfijas.py](ejercicios/02_expresiones_posfijas.py): Construcción y evaluación de un árbol de expresión. **Con error previo de nodo privado.**
- [03_conteo_por_nivel.py](ejercicios/03_conteo_por_nivel.py): Cantidad de nodos y completitud de un nivel.
- [04_nodos_hojas_y_altura.py](ejercicios/04_nodos_hojas_y_altura.py): Conteo de nodos y hojas, padre y altura.
- [05_decisiones_superheroes.py](ejercicios/05_decisiones_superheroes.py): Decisiones de sí/no para asignar un héroe.
- [06_heroes_y_villanos_avl.py](ejercicios/06_heroes_y_villanos_avl.py): Héroes y villanos: filtros, renombrado y separación en árboles.
- [07_criaturas_abb.py](ejercicios/07_criaturas_abb.py): Catálogo de criaturas con árbol binario de búsqueda.
- [08_criaturas_avl.py](ejercicios/08_criaturas_avl.py): Catálogo de criaturas con AVL y nombres normalizados.
- [09_huffman.py](ejercicios/09_huffman.py): Códigos binarios de Huffman a partir de frecuencias.
- [10_catalogo_pokemon_avl.py](ejercicios/10_catalogo_pokemon_avl.py): Catálogo Pokémon: diccionario, índices AVL y consultas.
- [11_catalogo_pokemon_tipos.py](ejercicios/11_catalogo_pokemon_tipos.py): Catálogo Pokémon por nombre, número y tipos, con datos en Python.

## Estructuras auxiliares

- [arbol_binario.py](estructuras/arbol_binario.py): ABB: nodos, inserción, búsqueda, recorridos y eliminación.
- [arbol_avl.py](estructuras/arbol_avl.py): AVL utilizado por el catálogo inicial y el árbol de decisiones.
- [arbol_avl_catalogos.py](estructuras/arbol_avl_catalogos.py): AVL utilizado por los catálogos de héroes, criaturas y Pokémon.
- [arbol_catalogo_base.py](estructuras/arbol_catalogo_base.py): Especialización que conserva los datos al reemplazar nodos.
- [cola.py](estructuras/cola.py): Cola FIFO de las implementaciones iniciales.
- [cola_recorridos.py](estructuras/cola_recorridos.py): Cola FIFO utilizada por los recorridos de los catálogos.

## Datos y explicación

- [catalogo_pokemon.py](datos/catalogo_pokemon.py): registros de Pokémon del catálogo con datos en Python.
- [Guía de catálogos](GUIA_CATALOGOS.md): operaciones de MCU, criaturas y Pokémon.

Las versiones de criaturas se distinguen por ABB o AVL. Los catálogos Pokémon se distinguen por sus datos y consultas; no son duplicados exactos.

## Ejecutar

Desde esta carpeta:

```powershell
py ./ejercicios/01_recorridos_y_conteos.py
```

Los ejercicios encuentran automáticamente los módulos de `estructuras/` y, cuando corresponde, los archivos de `datos/`. Conservá la carpeta completa del tema.

[Volver al índice general](../README.md) · [Consultar limitaciones](../00_documentacion/LIMITACIONES_CONOCIDAS.md)
