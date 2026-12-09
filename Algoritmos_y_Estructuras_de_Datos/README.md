# Algoritmos y Estructuras de Datos

Material de estudio organizado a partir de `codigo.zip`. Incluye los **22 archivos Python originales comentados en español**, con explicaciones de sus 176 funciones y métodos, incluidos los auxiliares internos. Los nombres de los ejercicios ahora indican su tema; los módulos que se importan conservan sus nombres.

## Cómo está organizada la carpeta

```text
Algoritmos_y_Estructuras_de_Datos/
├── README.md
├── 00_documentacion/
│   ├── GUIA_DE_ESTUDIO.md
│   ├── OBSERVACIONES_DEL_CODIGO.md
│   └── VERIFICACION.md
├── 01_arboles/
│   ├── README.md
│   ├── arbol.py                # ABB y operaciones básicas
│   ├── arbol_avl.py            # Alturas y rotaciones
│   ├── cola.py                 # Auxiliar para recorridos por niveles
│   ├── ejercicio_01_recorridos_y_conteos.py
│   ├── ejercicio_02_expresiones.py
│   ├── ejercicio_10_niveles.py
│   ├── ejercicio_11_nodos_hojas_y_altura.py
│   ├── ejercicio_13_decisiones_superheroes.py
│   ├── ejercicio_23_criaturas_mitologicas.py
│   ├── ejercicio_24_huffman.py
│   └── parcial_catalogo_pokemon.py
├── 02_grafos/
│   ├── README.md
│   ├── grafo.py                # Representación y algoritmos
│   ├── cola.py                 # FIFO para amplitud
│   ├── pila.py                 # LIFO para resultados
│   ├── heap.py                 # Cola de prioridad auxiliar
│   ├── ejemplo_recorridos_y_kruskal.py
│   ├── ejercicio_14_red_de_casa.py
│   ├── ejercicio_15_maravillas.py
│   └── parcial_star_wars.py
├── 03_heaps/
│   ├── README.md
│   ├── heap.py                # Heap máximo y mínimo generales
│   ├── HeapMax.py             # Versión especializada en pedidos
│   └── ejercicio_05_prioridad_pedidos.py
└── 99_respaldo_original/
    └── codigo_original.zip    # Copia íntegra del ZIP recibido
```

Los README de cada tema explican el propósito de todos sus archivos e indican su nombre de origen. Las carpetas temáticas mantienen juntas las implementaciones y sus ejercicios para conservar los imports locales. Las copias de `cola.py` y `heap.py` se mantienen por ese motivo. Los archivos generados `__pycache__` se excluyeron de la versión de estudio; siguen dentro del ZIP original de respaldo.

## Cómo ejecutar

Se requiere **Python 3.12 o posterior** por la sintaxis de algunas f-strings del original. No hay dependencias externas: `random`, `heapq`, `collections` y `math` pertenecen a la biblioteca estándar. Se verificó con Python 3.14.0.

1. Descomprimí el ZIP de entrega completo.
2. Abrí esta carpeta en tu editor o terminal.
3. Ejecutá un ejercicio por vez, por ejemplo:

```powershell
python .\01_arboles\ejercicio_10_niveles.py
python .\01_arboles\ejercicio_24_huffman.py
python .\02_grafos\ejemplo_recorridos_y_kruskal.py
python .\02_grafos\ejercicio_14_red_de_casa.py
python .\03_heaps\ejercicio_05_prioridad_pedidos.py
```

Si tu instalación usa el lanzador de Windows, podés reemplazar `python` por `py`. Para los demás ejercicios usá el mismo formato con su nombre de archivo. No hace falta ejecutar primero las estructuras auxiliares: los imports las cargan automáticamente. Evitá copiar un ejercicio aislado sin sus módulos del mismo tema.

`ejercicio_01_recorridos_y_conteos.py` imprime más de 5000 líneas y usa números aleatorios; su salida cambia entre ejecuciones. `ejercicio_13_decisiones_superheroes.py` pide respuestas en consola: acepta `sí` con tilde y `no`. Muchos ejercicios se ejecutan al importarlos porque el original no tiene un bloque `if __name__ == '__main__'`; por eso conviene ejecutarlos directamente.

## Qué se agregó y qué revisar antes de presentar

- Comentarios de cabecera con objetivo, funcionamiento y archivo de origen.
- Explicaciones de todas las clases, funciones y métodos.
- Comentarios sobre pasos relevantes: casos base, enlaces, acumuladores, prioridades, recorridos y reconstrucción de caminos.
- Notas de errores y limitaciones que ya estaban en el código.

Se conservaron las instrucciones ejecutables originales. **El ejercicio de expresiones sigue produciendo `AttributeError` por acceso a un nodo privado**, y otros ejercicios terminan pero tienen limitaciones lógicas. Consultá [las observaciones](00_documentacion/OBSERVACIONES_DEL_CODIGO.md) antes de presentarlos como soluciones terminadas. Esta entrega organiza y explica el material; no corrige silenciosamente los algoritmos.

Para estudiar, empezá por [la guía](00_documentacion/GUIA_DE_ESTUDIO.md), después leé cada estructura y finalmente sus ejercicios. El [informe de verificación](00_documentacion/VERIFICACION.md) detalla qué se comprobó.

## Actualización: árboles y grafos de EllianaDuarte11 — 9 de diciembre de 2026

Se incorporaron seis implementaciones comentadas de [Algoritmos-2026](https://github.com/EllianaDuarte11/Algoritmos-2026): dos ejercicios sin equivalente temático (MCU y red informática) y cuatro versiones diferentes de temas ya incluidos (criaturas, Pokémon, casa y Star Wars). Están en `01_arboles/aporte_elliana` y `02_grafos/aporte_elliana`, con sus dependencias. Los 22 archivos Python mencionados al inicio corresponden a la entrega inicial; esta actualización agrega 15 archivos Python y un JSON.

Consultá [el inventario, las explicaciones y las reparaciones](00_documentacion/APORTE_ELLIANA.md). Las afirmaciones anteriores sobre conservar todo el código original se refieren a la entrega inicial; las copias de este aporte incluyen las reparaciones puntuales documentadas.
