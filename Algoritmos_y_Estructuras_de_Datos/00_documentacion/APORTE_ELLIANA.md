# Ejercicios incorporados desde EllianaDuarte11

Se comparó el contenido de árboles y grafos del [repositorio Algoritmos-2026](https://github.com/EllianaDuarte11/Algoritmos-2026) con la carpeta local. Fuente consultada: commit `bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4`, el 9 de diciembre de 2026.

## Resultado de la comparación

Hay **dos ejercicios sin equivalente temático en la carpeta** y **cuatro implementaciones diferentes de temas ya presentes**. Se agregaron las seis implementaciones comentadas para que el material de árboles y grafos de esa fuente esté completo. Las versiones anteriores se conservan.

- **Nuevo — Árbol MCU, ejercicio 5.** Filtra héroes/villanos, busca por coincidencia parcial, cambia un nombre y genera dos árboles. [Código](../01_arboles/aporte_elliana/ejercicio_05_mcu.py). Origen: `ejercicio_5.Arbol.py`.
- **Nuevo — Red informática, grafos ejercicio 5.** Modela PC, notebooks, servidores, switches, routers e impresora; compara recorridos y caminos y cambia la ubicación de la impresora. [Código](../02_grafos/aporte_elliana/ejercicio_05_red_informatica.py). Origen: `graph_ejercicio_5.py`.
- **Variante — Criaturas, ejercicio 23.** Ya existía `01_arboles/ejercicio_23_criaturas_mitologicas.py`. La nueva versión usa AVL, claves normalizadas sin tildes, consultas que recorren todo el árbol y renombrado por eliminación/reinserción. [Código](../01_arboles/aporte_elliana/ejercicio_23_criaturas.py). Origen: `ejercicio_23.Arbol.py`.
- **Variante — Pokémon, ejercicio 1.** Ya existía `01_arboles/parcial_catalogo_pokemon.py`. Esta versión carga JSON, agrupa nombres por tipo y consulta debilidades, megaevolución y gigamax; no es la misma implementación ni el mismo conjunto de datos. [Código](../01_arboles/aporte_elliana/ejercicio_01_pokemon.py). Origen: `ejercicio_1_pokemon.py`.
- **Variante — Cableado de casa, ejercicio 14.** Ya existía `02_grafos/ejercicio_14_red_de_casa.py`. Esta versión incluye distancias distintas y una función local de Dijkstra con diccionarios de distancias/predecesores. Sus resultados no deben compararse como si usara el mismo grafo. [Código](../02_grafos/aporte_elliana/ejercicio_14_casa.py). Origen: `graph_ejercicio_14.py`.
- **Variante — Star Wars, ejercicio 2.** Ya existía `02_grafos/parcial_star_wars.py`. La nueva versión usa un módulo de datos, Kruskal con componentes como listas (para manejar nombres con guiones), caminos mínimos y consultas adicionales. [Código](../02_grafos/aporte_elliana/ejercicio_02_starwars.py). Origen: `ejercicio_2_starwars.py`.

No se incluyeron los ejercicios de listas, pilas o recursividad de esa fuente porque esta incorporación corresponde a árboles y grafos. `tree (1).py` es un duplicado exacto de `tree.py`; alcanza con una copia. `pokemon_data.py` es una presentación alternativa de datos y no es importado por estos ejercicios: se incluye `pokemon.json`, que sí se lee al ejecutarlos.

## Organización y comentarios

Las subcarpetas `01_arboles/aporte_elliana` y `02_grafos/aporte_elliana` mantienen sus propios módulos auxiliares. Así no se reemplazan las implementaciones existentes ni se mezclan APIs incompatibles. Los módulos auxiliares nuevos también están comentados.

Los comentarios explican propósito, parámetros, estructuras de datos, condiciones, ciclos, recursividad, retornos, prioridades y reconstrucción de caminos. Las guías de cada aporte explican cómo seguir y ejecutar los ejemplos:

- [Árboles: explicación y ejecución](../01_arboles/aporte_elliana/README.md).
- [Grafos: explicación y ejecución](../02_grafos/aporte_elliana/README.md).

Desde `Algoritmos_y_Estructuras_de_Datos`, por ejemplo:

```powershell
python ./01_arboles/aporte_elliana/ejercicio_05_mcu.py
python ./02_grafos/aporte_elliana/ejercicio_05_red_informatica.py
```

## Reparaciones puntuales en las copias nuevas

Se corrigieron problemas de la fuente que impedían ejecutar o afectaban los resultados de los ejemplos. No se modificó el código anterior de la carpeta.

1. `ejercicio_01_pokemon.py`: se restituyó `if nodo is None` al cargar el índice de tipos; el original tenía un `else` sin su condición.
2. `graph.py`: se corrigió `from list_ import List` a `from list import List`, correspondiente al archivo disponible.
3. `stack (1).py` se incorporó como `stack.py`, el nombre que importa `graph.py`.
4. `graph.py`, Dijkstra: se quitó la asignación de prioridad previa a `change_priority`; esa función necesita el valor anterior para decidir cómo reordenar el heap.
5. `tree.py`: al reemplazar un nodo con dos hijos se copian tanto la clave como sus datos `other_values`, para conservar su asociación.

La lógica ejecutable de los nuevos archivos coincide con la fuente después de esas reparaciones documentadas. El respaldo `99_respaldo_original/elliana_arboles_grafos_originales.zip` conserva los 15 archivos fuente sin reparaciones ni comentarios agregados. Se verificó cada identificador de blob Git contra la fuente. [Procedencia y mapa de archivos](APORTE_ELLIANA_PROCEDENCIA.json).

## Particularidades conservadas

- `tree.py` y `graph.py` traen demostraciones al final; algunos ejercicios silencian su salida al importarlos. Los números iniciales que pueden aparecer corresponden a esas demostraciones.
- El método base llamado `postorden` recorre derecha–raíz–izquierda, es decir, orden descendente; no es el postorden convencional.
- `inorden_villain` de la clase base no llama a su auxiliar. El ejercicio MCU lo sobrescribe con una versión que sí ejecuta el recorrido.
- El formato textual de Kruskal en `graph.py` tiene límites con nombres que contengan sus separadores; el ejercicio Star Wars implementa una alternativa con aristas estructuradas.
- Los caminos mínimos de Star Wars minimizan la suma de episodios compartidos; eso es el peso del ejercicio, no una medida de relación más fuerte.

El detalle de ejecución está en [APORTE_ELLIANA_VERIFICACION.md](APORTE_ELLIANA_VERIFICACION.md).
