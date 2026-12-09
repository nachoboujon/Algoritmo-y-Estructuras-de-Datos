# Origen del material y diferencias entre versiones

La colección reúne el material del ZIP inicial y ejercicios de árboles y grafos de [Algoritmos-2026](https://github.com/EllianaDuarte11/Algoritmos-2026), consultado en el commit `bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4`. Los enlaces fuente se mantienen como atribución; las carpetas y archivos se nombran por su función.

## Contenido y variantes

- **Héroes y villanos AVL:** incorpora filtros, cambio de nombre y separación de registros en dos árboles. [Código](../01_arboles/ejercicios/06_heroes_y_villanos_avl.py).
- **Red informática:** incorpora equipos, switches, routers, servidores e impresora con recorridos y rutas. [Código](../02_grafos/ejercicios/02_red_informatica.py).
- **Criaturas:** [versión ABB](../01_arboles/ejercicios/07_criaturas_abb.py) y [versión AVL](../01_arboles/ejercicios/08_criaturas_avl.py). La segunda normaliza nombres sin tildes, recorre el catálogo y renombra mediante eliminación/reinserción.
- **Pokémon:** [catálogo con diccionario e índices AVL](../01_arboles/ejercicios/10_catalogo_pokemon_avl.py) y [catálogo con tipos, debilidades y formas](../01_arboles/ejercicios/11_catalogo_pokemon_tipos.py). Difieren en los datos y consultas: la segunda versión incluye debilidades y formas especiales.
- **Casa:** [grafo de diccionarios](../02_grafos/ejercicios/03_cableado_casa_diccionarios.py) y [grafo de objetos](../02_grafos/ejercicios/04_cableado_casa_objetos.py). También cambian sus distancias; no representan el mismo problema numérico.
- **Star Wars:** [grafo de diccionarios](../02_grafos/ejercicios/06_personajes_star_wars_diccionarios.py) y [grafo de objetos](../02_grafos/ejercicios/07_personajes_star_wars_objetos.py). La segunda usa datos externos y Kruskal con aristas estructuradas para soportar nombres con guiones.

Los módulos auxiliares de ambas implementaciones se conservan con nombres diferentes. No son intercambiables sólo por compartir nombres de métodos.

## Correcciones que ya incluían los catálogos y redes

Antes de esta reorganización se habían aplicado estas reparaciones a las copias incorporadas:

1. Se restituyó una condición faltante en la carga de tipos de Pokémon.
2. Se corrigió el import de la lista que utiliza el grafo de objetos.
3. La pila se guardó con un nombre compatible con su import.
4. Dijkstra conserva la prioridad anterior hasta que la operación de cambio pueda reordenar el heap.
5. Al reemplazar un nodo del árbol con dos hijos se conservan tanto la clave como sus datos asociados.

Los nombres actuales de esos módulos aparecen en [PROCEDENCIA_CATALOGOS_Y_REDES.json](PROCEDENCIA_CATALOGOS_Y_REDES.json). Ese archivo conserva el nombre y el identificador Git de cada fuente, además de su ubicación y huella actuales.

## Reorganización actual

La reorganización sólo cambia nombres, ubicaciones e instrucciones de localización/importación. Se compararon los 19 ejercicios antes y después y conservaron sus resultados o excepciones. Los dos ZIP de respaldo que ya no estaban en la carpeta no se recrearon; las versiones publicadas previamente siguen disponibles en el historial de Git.

Consultá [el índice](INDICE_EJERCICIOS.md), [las limitaciones conocidas](LIMITACIONES_CONOCIDAS.md) y [la verificación actual](REORGANIZACION_Y_VERIFICACION.md).

## Datos del catálogo Pokémon

Los registros de Pokémon se guardan como una lista de diccionarios en `01_arboles/datos/catalogo_pokemon.py`. Se sustituyó el JSON por un módulo Python y se verificó que el ejercicio produce exactamente la misma salida.
