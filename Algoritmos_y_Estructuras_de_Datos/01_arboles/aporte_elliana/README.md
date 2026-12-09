# Aporte de EllianaDuarte11: árboles

Estos archivos se incorporaron el 9 de diciembre de 2026 desde [Algoritmos-2026](https://github.com/EllianaDuarte11/Algoritmos-2026). Conservá juntos los ejercicios y sus módulos auxiliares de esta carpeta: sus APIs son diferentes de las estructuras que ya existían en el directorio superior.

La comparación con el material previo, los nombres originales y las reparaciones están en [APORTE_ELLIANA.md](../../00_documentacion/APORTE_ELLIANA.md).

# Árboles binarios y AVL

Cada nodo guarda una clave `value`, un registro `other_values`, dos hijos (`left`, `right`) y su altura. En un árbol de búsqueda, las claves menores van a la izquierda y las mayores a la derecha. El AVL mantiene las alturas equilibradas mediante rotaciones.

## Archivos auxiliares

- `tree.py` implementa el árbol: inserción, búsqueda, eliminación, rotaciones y recorridos.
- `arbol_base.py` define `ArbolBase`, una especialización que conserva los datos al reemplazar nodos con dos hijos. La copia comentada de `tree.py` también incluye esa corrección.
- `queue_.py` aporta la cola FIFO usada en los recorridos por nivel.
- `pokemon.json` contiene los datos que lee el ejercicio de Pokémon. Los campos del JSON son `nombre`, `numero`, `tipos`, `debilidades`, `mega` y `gigamax`; los dos últimos son indicadores booleanos.

**Inorden** visita izquierda–raíz–derecha y devuelve claves ascendentes. **Preorden** visita raíz–izquierda–derecha. **Por nivel** usa una cola y procesa la raíz, sus hijos, sus nietos, etc. Los métodos llamados `postorden` en este material realmente recorren derecha–raíz–izquierda y muestran claves descendentes.

## ejercicio_05_mcu.py — MCU

1. `ArbolMCU` hereda las operaciones de `BinaryTree`. `cargar` usa el nombre como clave y `{'is_villain': ...}` como dato adicional.
2. `PERSONAJES` contiene los registros de entrada: `True` identifica villanos y `False`, héroes.
3. `inorden_villain` lista villanos alfabéticamente. Los métodos heredados permiten filtrar héroes por prefijo y contarlos.
4. `buscar_por_proximidad` recorre el árbol completo para buscar un fragmento dentro del nombre, ignorando mayúsculas.
5. `modificar_nombre` elimina e inserta el nodo: cambiar la clave directamente podría romper el orden del árbol.
6. `generar_bosque` crea dos árboles y reparte los registros según sean héroes o villanos. `contar_nodos` y `listar_alfabetico` verifican los resultados.

El ejemplo busca `Dr. Strange` y lo reinserta como `Doctor Strange`.

## ejercicio_23_criaturas.py — criaturas mitológicas

1. `clave` elimina tildes y convierte a minúsculas; se usa para ordenar y buscar. El nombre con su escritura original queda en los datos.
2. `ArbolCriaturas.cargar` registra nombre, vencedor, descripción y captor. `None` representa que no hay vencedor o captor registrado.
3. Las consultas recorren el árbol para listar criaturas, obtener su ficha o filtrar por vencedor.
4. `ranking_vencedores` cuenta derrotas por héroe/dios y ordena por cantidad descendente; el nombre desempata.
5. `capturar` y `registrar_derrota` actualizan campos diferentes. Capturar no cambia automáticamente al vencedor.
6. `buscar_por_coincidencia` permite encontrar fragmentos sin depender de tildes o mayúsculas.
7. `eliminar` quita nodos y `renombrar` elimina/reinserta conservando los datos. `listar_por_nivel` usa una cola para imprimir nombres reales, no sus claves normalizadas.

## ejercicio_01_pokemon.py — tres índices

1. Localiza `pokemon.json` junto al programa mediante `__file__`, lo abre en UTF-8 y carga la lista con `json.load`.
2. Crea tres árboles: clave de nombre → registro; clave de número → registro; clave de tipo → lista de nombres.
3. Al cargar un tipo, crea su nodo si aún no existe; si existe, agrega otro nombre. Ese `if` faltaba en el original y se restituyó.
4. Las búsquedas exactas por número aprovechan el índice; las búsquedas parciales por nombre recorren todo el árbol.
5. `nombres_por_tipo` consulta el índice de tipos. `listar_ascendente` usa el orden del árbol que recibe, por número o por nombre.
6. `debiles_frente_a` compara los tipos del atacante con las debilidades registradas de cada Pokémon.
7. `mostrar_tipos_y_cantidad` cuenta nombres por tipo. `contar` suma los indicadores `mega` o `gigamax` verdaderos.

## Ejecutar

Conservá los archivos auxiliares junto a los ejercicios:

```powershell
python "ejercicio_05_mcu.py"
python "ejercicio_23_criaturas.py"
python "ejercicio_01_pokemon.py"
```

Algunos programas muestran primero números de una demostración interna de `tree.py`. Están conservados del material original.
