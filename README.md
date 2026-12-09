# Algoritmos y Estructuras de Datos

Material de estudio en Python con código comentado y **19 ejercicios** organizados por tema: **11 de árboles, 7 de grafos y 1 de heaps**.

## Elegí qué estudiar

- [Árboles](01_arboles/README.md): búsquedas, recorridos, niveles, decisiones, expresiones, Huffman y catálogos.
- [Grafos](02_grafos/README.md): recorridos, redes, caminos mínimos, cableado, maravillas y personajes.
- [Heaps y prioridades](03_heaps/README.md): montículos mínimos/máximos y atención de pedidos.
- [Índice completo de ejercicios](00_documentacion/INDICE_EJERCICIOS.md): todos los archivos, su finalidad y sus versiones.
- [Guía de estudio](00_documentacion/GUIA_ESTUDIO.md): conceptos y cómo explicar los algoritmos.

## Organización

```text
Algoritmos/
├── README.md
├── .gitignore
├── 00_documentacion/       # Guía, índice, procedencia y verificaciones
├── 01_arboles/
│   ├── README.md
│   ├── GUIA_CATALOGOS.md
│   ├── ejercicios/        # 11 programas para ejecutar y estudiar
│   ├── estructuras/       # ABB, AVL y colas que utilizan
│   └── datos/             # Catálogo Pokémon en Python
├── 02_grafos/
│   ├── README.md
│   ├── GUIA_REDES_Y_CAMINOS.md
│   ├── ejercicios/        # 7 programas de recorridos, redes y caminos
│   ├── estructuras/       # Grafos, listas, heaps, colas y pilas auxiliares
│   └── datos/             # Personajes y relaciones de Star Wars
└── 03_heaps/
    ├── README.md
    ├── ejercicios/        # Atención de pedidos
    └── estructuras/       # Heaps generales y heap de pedidos
```

Los números de los archivos indican **el orden sugerido de estudio**, no la numeración oficial de los TP. Las variantes se distinguen por su estructura o fuente de datos: `abb`, `avl`, `tipos`, `diccionarios` u `objetos`.

## Ejecutar un ejercicio

Usá **Python 3.12 o posterior**. No se necesitan paquetes externos. Desde esta carpeta:

```powershell
py .\01_arboles\ejercicios\03_conteo_por_nivel.py
py .\01_arboles\ejercicios\09_huffman.py
py .\02_grafos\ejercicios\02_red_informatica.py
py .\03_heaps\ejercicios\01_atencion_pedidos.py
```

También podés usar `python` si ese comando está configurado en tu equipo. Cada ejercicio localiza automáticamente las estructuras y los datos de su tema; podés ejecutarlo desde otra carpeta usando su ruta completa. Los módulos de `estructuras/` definen las clases y no necesitan ejecutarse antes.

El ejercicio de decisiones pide `sí` o `no` por consola. El de recorridos con números aleatorios genera mucha salida y cambia sus datos en cada ejecución.

## Sobre el material

Se conservaron los comentarios y las versiones diferentes de los ejercicios. La reorganización cambió ubicaciones, nombres de módulos y rutas de carga, manteniendo el comportamiento de los 19 ejemplos.

El ejercicio `02_expresiones_posfijas.py` conserva un `AttributeError` previo al construir el nodo de expresión. El árbol de decisiones conserva su limitación al detectar hojas. Que los demás programas terminen no demuestra que resuelvan todos los casos posibles. Consultá [las limitaciones conocidas](00_documentacion/LIMITACIONES_CONOCIDAS.md).

- [Origen del material y diferencias entre versiones](00_documentacion/ORIGEN_Y_VARIANTES.md).
- [Qué cambió de ubicación y cómo se comprobó](00_documentacion/REORGANIZACION_Y_VERIFICACION.md).

Las referencias a los repositorios fuente permanecen en la documentación y en las cabeceras de los códigos para conservar su procedencia.

## Cómo leer los comentarios

Cada ejercicio comienza explicando para qué sirve, qué datos usa, qué resultado muestra y un ejemplo para seguirlo a mano. Después, los comentarios junto a los bloques explican por qué se hace cada paso. Por ejemplo: recordar desde qué habitación llegamos permite reconstruir una ruta; no es sólo guardar un valor en un diccionario.

Los archivos de `estructuras/` explican las operaciones de las clases con ejemplos simples de fila, pila, puntos conectados y casillas de un árbol.
