# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/ejercicio_1_pokemon.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Crea índices de Pokémon por nombre, número y tipo.
# Origen: ejercicio_1_pokemon.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga json para utilizar sus funciones en este archivo.
# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

import json
# Carga os para utilizar sus funciones en este archivo.
import os

# Carga ArbolBase desde arbol_base para reutilizar sus operaciones.
from arbol_catalogo_base import ArbolBase
# Se leen los datos de los Pokémons desde el archivo pokemon.json (carpeta datos del tema)
# Guarda en carpeta el resultado de os.path.dirname con los argumentos indicados.
carpeta = str(_carpeta_tema / 'datos')
# Abre el archivo de datos y asegura su cierre al salir del bloque.
with open(os.path.join(carpeta, 'pokemon.json'), encoding='utf-8') as archivo:
    # Guarda en pokemons el resultado de json.load con los argumentos indicados.
    pokemons = json.load(archivo)


# ---------------------------------------------------------------
# Tres árboles, uno por cada índice pedido
# ---------------------------------------------------------------
# Guarda en arbol_nombres el resultado de ArbolBase con los argumentos indicados.
arbol_nombres = ArbolBase()   # clave: nombre   -> datos del Pokémon
# Guarda en arbol_numeros el resultado de ArbolBase con los argumentos indicados.
arbol_numeros = ArbolBase()   # clave: número   -> datos del Pokémon
# Guarda en arbol_tipos el resultado de ArbolBase con los argumentos indicados.
arbol_tipos = ArbolBase()     # clave: tipo     -> lista con los nombres de los Pokémons de ese tipo

# Carga cada Pokémon en los índices para poder consultarlo por distintas claves.
# Recorre pokemons; en cada vuelta poke recibe el elemento correspondiente.
for poke in pokemons:
    # Inserta la clave poke['nombre'] y, si se indica, conserva sus datos asociados en el árbol.
    arbol_nombres.insert_node(poke['nombre'], poke)
    # Inserta la clave poke['numero'] y, si se indica, conserva sus datos asociados en el árbol.
    arbol_numeros.insert_node(poke['numero'], poke)
    # Recorre poke['tipos']; en cada vuelta guarda el elemento en tipo.
    # Recorre poke['tipos']; en cada vuelta tipo recibe el elemento correspondiente.
    for tipo in poke['tipos']:
        # Guarda en nodo el resultado de buscar en arbol_tipos; comprobá si existe antes de usarlo.
        nodo = arbol_tipos.search(tipo)
        # Crea el tipo si todavía no existe; de lo contrario agrega otro nombre.
        # Si nodo no existe, aplica el caso vacío o el final de esta búsqueda.
        if nodo is None:
            # Inserta la clave tipo y, si se indica, conserva sus datos asociados en el árbol.
            arbol_tipos.insert_node(tipo, [poke['nombre']])
        else:
            # Agrega poke['nombre'] al final de nodo.other_values.
            nodo.other_values.append(poke['nombre'])


# ---------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------
# Imprime los campos del diccionario de un Pokémon con etiquetas legibles.
def mostrar_datos(poke):
    print('Nombre:', poke['nombre'])
    print('Número:', poke['numero'])
    print('Tipos:', ', '.join(poke['tipos']))
    print('Debilidades:', ', '.join(poke['debilidades']))
    print('Mega evolución:', 'Sí' if poke['mega'] else 'No')
    print('Gigamax:', 'Sí' if poke['gigamax'] else 'No')
    print()


# Busca una clave numérica y presenta los datos asociados si la encuentra.
# Parámetro arbol: árbol que se consulta o construye.
def buscar_por_numero(arbol, numero):
    # Guarda en nodo el resultado de buscar en arbol; comprobá si existe antes de usarlo.
    nodo = arbol.search(numero)
    # Continúa sólo si nodo contiene un dato o nodo existente.
    if nodo is not None:
        mostrar_datos(nodo.other_values)
    else:
        print('No hay un Pokémon con el número', numero)


# Recorre todos los nombres y encuentra los que contienen el fragmento sin distinguir mayúsculas.
# Parámetro arbol: árbol que se consulta o construye.
# Parámetro texto: cadena de entrada cuyos caracteres se contarán.
def buscar_por_proximidad(arbol, texto):
    # muestra los Pokémons cuyo nombre comienza o contiene el texto
    # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def recorrer(root):
        # Procesa sólo nodos existentes; None representa un subárbol vacío.
        # Continúa sólo si root contiene un dato o nodo existente.
        if root is not None:
            recorrer(root.left)
            # Ejecuta esta rama cuando se cumple: texto.lower() in root.value.lower().
            if texto.lower() in root.value.lower():
                mostrar_datos(root.other_values)
            recorrer(root.right)
    recorrer(arbol.root)


# Busca el tipo y muestra en orden los nombres almacenados en ese nodo.
# Parámetro arbol: árbol que se consulta o construye.
def nombres_por_tipo(arbol, tipo):
    # Guarda en nodo el resultado de buscar en arbol; comprobá si existe antes de usarlo.
    nodo = arbol.search(tipo)
    # Continúa sólo si nodo contiene un dato o nodo existente.
    if nodo is not None:
        # Recorre sorted(nodo.other_values); en cada vuelta guarda el elemento en nombre.
        # Recorre sorted(nodo.other_values); en cada vuelta nombre recibe el elemento correspondiente.
        for nombre in sorted(nodo.other_values):
            print(nombre)
    else:
        print('No hay Pokémons de tipo', tipo)


# Recorre en inorden el índice recibido e imprime número y nombre.
# Parámetro arbol: árbol que se consulta o construye.
def listar_ascendente(arbol):
    # sirve para el árbol de números y para el de nombres (recorrido inorden)
    # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def recorrer(root):
        # Procesa sólo nodos existentes; None representa un subárbol vacío.
        # Continúa sólo si root contiene un dato o nodo existente.
        if root is not None:
            recorrer(root.left)
            print(root.other_values['numero'], '-', root.other_values['nombre'])
            recorrer(root.right)
    recorrer(arbol.root)


# Toma los tipos del atacante y muestra Pokémon con alguna debilidad coincidente.
# Parámetro arbol: árbol que se consulta o construye.
def debiles_frente_a(arbol, nombre):
    # busca el Pokémon, toma sus tipos y muestra los que son débiles a alguno de esos tipos
    # Guarda en nodo el resultado de buscar en arbol; comprobá si existe antes de usarlo.
    nodo = arbol.search(nombre)
    # Si nodo no existe, aplica el caso vacío o el final de esta búsqueda.
    if nodo is None:
        print('No se encontró a', nombre)
        # Termina esta llamada sin entregar un valor explícito.
        return
    # Guarda en tipos_ataque el dato de nodo.other_values ubicado en la posición o clave 'tipos'.
    tipos_ataque = nodo.other_values['tipos']

    # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def recorrer(root):
        # Procesa sólo nodos existentes; None representa un subárbol vacío.
        # Continúa sólo si root contiene un dato o nodo existente.
        if root is not None:
            recorrer(root.left)
            # Recorre tipos_ataque; en cada vuelta guarda el elemento en tipo.
            # Recorre tipos_ataque; en cada vuelta tipo recibe el elemento correspondiente.
            for tipo in tipos_ataque:
                # Ejecuta esta rama cuando se cumple: tipo in root.other_values['debilidades'].
                if tipo in root.other_values['debilidades']:
                    print(root.value)
                    # Termina el ciclo actual: ya no necesita seguir revisando sus elementos.
                    break
            recorrer(root.right)
    print('Débiles frente a', nombre, '(' + ', '.join(tipos_ataque) + '):')
    recorrer(arbol.root)


# Recorre el índice de tipos y muestra cuántos nombres contiene cada nodo.
# Parámetro arbol: árbol que se consulta o construye.
def mostrar_tipos_y_cantidad(arbol):
    # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def recorrer(root):
        # Procesa sólo nodos existentes; None representa un subárbol vacío.
        # Continúa sólo si root contiene un dato o nodo existente.
        if root is not None:
            recorrer(root.left)
            print(root.value, ':', len(root.other_values))
            recorrer(root.right)
    recorrer(arbol.root)


# Suma los registros cuyo campo booleano cumple la condición; en un árbol vacío devuelve cero.
# Parámetro arbol: árbol que se consulta o construye.
def contar(arbol, campo):
    # cuenta los Pokémons donde el campo ('mega' o 'gigamax') es True
    # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
    # Parámetro root: raíz del árbol o subárbol que se está procesando.
    def recorrer(root):
        # Caso base: el subárbol vacío detiene esta rama de la recursión.
        # Si root no existe, aplica el caso vacío o el final de esta búsqueda.
        if root is None:
            # Entrega a quien llamó la función 0.
            return 0
        # Guarda en cantidad la suma de los resultados recursivos de las dos ramas.
        cantidad = recorrer(root.left) + recorrer(root.right)
        # Ejecuta esta rama cuando se cumple: root.other_values[campo].
        if root.other_values[campo]:
            # Incrementa cantidad en uno por el elemento que acaba de cumplir la condición.
            cantidad += 1
        # Entrega a quien llamó la función cantidad.
        return cantidad
    # Entrega a quien llamó la función el resultado de recorrer con los argumentos indicados.
    return recorrer(arbol.root)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
print('Pokémons cargados:', len(pokemons))

print('\n--- Datos de un Pokémon por número (25) ---')
buscar_por_numero(arbol_numeros, 25)

print('--- Datos por nombre, búsqueda por proximidad ("bul") ---')
buscar_por_proximidad(arbol_nombres, 'bul')

print('--- Datos por nombre, búsqueda por proximidad ("char") ---')
buscar_por_proximidad(arbol_nombres, 'char')

# Recorre ['fantasma', 'fuego', 'acero', 'eléctrico']; en cada vuelta guarda el elemento en tipo.
# Recorre ['fantasma', 'fuego', 'acero', 'eléctrico']; en cada vuelta tipo recibe el elemento
# correspondiente.
for tipo in ['fantasma', 'fuego', 'acero', 'eléctrico']:
    print('\n--- Pokémons de tipo', tipo, '---')
    nombres_por_tipo(arbol_tipos, tipo)

print('\n--- Listado ascendente por número ---')
listar_ascendente(arbol_numeros)

print('\n--- Listado ascendente por nombre ---')
listar_ascendente(arbol_nombres)

print('\n--- Listado por nivel (por nombre) ---')
arbol_nombres.by_level()

# Recorre ['Jolteon', 'Lycanroc', 'Tyrantrum']; en cada vuelta guarda el elemento en atacante.
# Recorre ['Jolteon', 'Lycanroc', 'Tyrantrum']; en cada vuelta atacante recibe el elemento
# correspondiente.
for atacante in ['Jolteon', 'Lycanroc', 'Tyrantrum']:
    print()
    debiles_frente_a(arbol_nombres, atacante)

print('\n--- Tipos y cantidad de Pokémons de cada tipo ---')
mostrar_tipos_y_cantidad(arbol_tipos)

print('\nPokémons con mega evolución:', contar(arbol_nombres, 'mega'))
print('Pokémons con forma gigamax:', contar(arbol_nombres, 'gigamax'))
