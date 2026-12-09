# Grafos

## Ejercicios

Ejecutá los archivos de `ejercicios/`. El prefijo numérico indica un orden de lectura sugerido.

- [01_recorridos_y_arbol_minimo.py](ejercicios/01_recorridos_y_arbol_minimo.py): Grafo introductorio: conexiones y Kruskal.
- [02_red_informatica.py](ejercicios/02_red_informatica.py): Red informática: equipos, rutas y cambio de impresora.
- [03_cableado_casa_diccionarios.py](ejercicios/03_cableado_casa_diccionarios.py): Casa: cableado y ruta mínima con grafo de diccionarios.
- [04_cableado_casa_objetos.py](ejercicios/04_cableado_casa_objetos.py): Casa: cableado y ruta mínima con grafo de objetos.
- [05_maravillas_mundo.py](ejercicios/05_maravillas_mundo.py): Maravillas: componentes, distancias y países.
- [06_personajes_star_wars_diccionarios.py](ejercicios/06_personajes_star_wars_diccionarios.py): Personajes y episodios con grafo de diccionarios.
- [07_personajes_star_wars_objetos.py](ejercicios/07_personajes_star_wars_objetos.py): Personajes, bosque y caminos con grafo de objetos.

## Estructuras auxiliares

- [grafo_diccionarios.py](estructuras/grafo_diccionarios.py): Grafo con vértices y aristas representados mediante diccionarios.
- [grafo_objetos.py](estructuras/grafo_objetos.py): Grafo con objetos para vértices y aristas y listas con criterios.
- [heap.py](estructuras/heap.py): Heap general utilizado por el grafo de diccionarios.
- [heap_prioridades.py](estructuras/heap_prioridades.py): Heap de prioridad utilizado por el grafo de objetos.
- [lista_ordenada.py](estructuras/lista_ordenada.py): Lista con criterios de ordenamiento y búsqueda.
- [cola.py](estructuras/cola.py): Cola FIFO auxiliar del grafo de diccionarios.
- [cola_recorridos.py](estructuras/cola_recorridos.py): Cola FIFO auxiliar del grafo de objetos.
- [pila.py](estructuras/pila.py): Pila auxiliar de las rutas con grafo de diccionarios.
- [pila_caminos.py](estructuras/pila_caminos.py): Pila de resultados para caminos en el grafo de objetos.

## Datos y explicación

- [personajes_star_wars.py](datos/personajes_star_wars.py): nombres y relaciones ponderadas por episodios.
- [Guía de redes y caminos](GUIA_REDES_Y_CAMINOS.md): red informática, casa y personajes.

Las variantes de casa y Star Wars usan grafos distintos y representaciones diferentes. Compará los datos de entrada antes de comparar sus resultados.

## Ejecutar

Desde esta carpeta:

```powershell
py ./ejercicios/01_recorridos_y_arbol_minimo.py
```

Los ejercicios encuentran automáticamente los módulos de `estructuras/` y, cuando corresponde, los archivos de `datos/`. Conservá la carpeta completa del tema.

[Volver al índice general](../README.md) · [Consultar limitaciones](../00_documentacion/LIMITACIONES_CONOCIDAS.md)
