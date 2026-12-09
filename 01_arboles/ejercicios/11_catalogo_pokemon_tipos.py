# EJERCICIO
# Consultar Pokémon, debilidades y formas especiales
#
# PARA QUÉ SIRVE
# Organizar el catálogo para buscar por número, parte del nombre o tipo, y consultar debilidades y
# formas especiales.
#
# DATOS QUE USA
# Los 127 registros se importan de datos/catalogo_pokemon.py. Son listas y diccionarios de Python;
# no se utiliza JSON.
#
# IDEA PARA ENTENDERLO
# Un árbol usa nombres, otro usa números y otro agrupa nombres por tipo. Cada uno permite una
# forma distinta de consultar los mismos Pokémon.
#
# QUÉ VAS A VER
# Se muestra la ficha del número 25, búsquedas como bul y char, listados, debilidades y cantidades
# con megaevolución o gigamax.
#
# EJEMPLO PARA SEGUIRLO
# Por ejemplo, buscar el tipo fuego recupera la lista de nombres guardada bajo ese tipo. Buscar 25
# muestra a Pikachu.
#

# NOMBRES QUE APARECEN EN EL CÓDIGO
# root: nodo desde el que estamos trabajando; left: su hijo izquierdo; right: su hijo derecho.
# value: el valor usado para ordenar; other_value u other_values: su ficha con más información.
# Cuando una función se llama a sí misma con un hijo, repite la misma tarea en esa rama menor.
#

# PREPARACIÓN. Estas líneas permiten encontrar las clases auxiliares de este tema. No resuelven el
# ejercicio; el trabajo con los datos empieza después de los imports.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from arbol_catalogo_base import ArbolBase
_sistema.path.insert(0, str(_carpeta_tema / "datos"))
# PASO 1. Traemos la lista de registros de otro archivo Python. Todavía no son árboles: son las
# fichas que vamos a organizar.
from catalogo_pokemon import pokemons

# PASO 2. Creamos tres formas de acceso al mismo catálogo: nombre, número y tipo.
arbol_nombres = ArbolBase()
arbol_numeros = ArbolBase()
arbol_tipos = ArbolBase()

for poke in pokemons:
    arbol_nombres.insert_node(poke['nombre'], poke)
    arbol_numeros.insert_node(poke['numero'], poke)
    for tipo in poke['tipos']:
        # Un tipo puede pertenecer a muchos Pokémon. Si el nodo de ese tipo ya existe, agregamos
        # otro nombre a su lista; si no, lo creamos.
        nodo = arbol_tipos.search(tipo)
        if nodo is None:
            arbol_tipos.insert_node(tipo, [poke['nombre']])
        else:
            nodo.other_values.append(poke['nombre'])

# Recibe la ficha de un Pokémon, que es un diccionario, y muestra sus campos con nombres fáciles de
# leer.
def mostrar_datos(poke):
    print('Nombre:', poke['nombre'])
    print('Número:', poke['numero'])
    print('Tipos:', ', '.join(poke['tipos']))
    print('Debilidades:', ', '.join(poke['debilidades']))
    print('Mega evolución:', 'Sí' if poke['mega'] else 'No')
    print('Gigamax:', 'Sí' if poke['gigamax'] else 'No')
    print()

# Recibe un árbol ordenado por número y el número buscado. Muestra la ficha si existe o un aviso si
# falta.
def buscar_por_numero(arbol, numero):
    nodo = arbol.search(numero)
    if nodo is not None:
        # La búsqueda devuelve un nodo del árbol. Su atributo other_values contiene la ficha
        # completa que queremos mostrar.
        mostrar_datos(nodo.other_values)
    else:
        print('No hay un Pokémon con el número', numero)

# Recibe un árbol y un fragmento, como bul. Muestra fichas cuyo nombre contiene ese fragmento en
# cualquier posición, sin distinguir mayúsculas.
def buscar_por_proximidad(arbol, texto):
    def recorrer(root):
        if root is not None:
            recorrer(root.left)
            # Buscamos un fragmento en cualquier parte del nombre, sin distinguir mayúsculas. "char"
            # puede coincidir con varios nombres.
            if texto.lower() in root.value.lower():
                mostrar_datos(root.other_values)
            recorrer(root.right)
    recorrer(arbol.root)

# Recibe el árbol que agrupa tipos y un tipo, como fuego. Muestra de A a Z los nombres guardados en
# ese grupo.
def nombres_por_tipo(arbol, tipo):
    nodo = arbol.search(tipo)
    if nodo is not None:
        # En el árbol de tipos, other_values es una lista de nombres. La ordenamos para mostrar ese
        # grupo de A a Z.
        for nombre in sorted(nodo.other_values):
            print(nombre)
    else:
        print('No hay Pokémons de tipo', tipo)

# Recibe un árbol de nombres o números y muestra las fichas en el orden de esa clave: de A a Z o de
# menor a mayor.
def listar_ascendente(arbol):
    def recorrer(root):
        if root is not None:
            recorrer(root.left)
            print(root.other_values['numero'], '-', root.other_values['nombre'])
            recorrer(root.right)
    recorrer(arbol.root)

# Recibe el nombre de un atacante. Busca sus tipos y muestra los Pokémon que tienen debilidad frente
# a alguno de esos tipos.
def debiles_frente_a(arbol, nombre):
    nodo = arbol.search(nombre)
    if nodo is None:
        print('No se encontró a', nombre)
        return
    # Primero obtenemos los tipos del atacante. Después revisamos qué fichas tienen debilidad frente
    # a alguno de ellos.
    tipos_ataque = nodo.other_values['tipos']

    def recorrer(root):
        if root is not None:
            recorrer(root.left)
            for tipo in tipos_ataque:
                # Si alguno de los ataques coincide con una debilidad, mostramos ese Pokémon una
                # sola vez y dejamos de probar los otros tipos para esa ficha.
                if tipo in root.other_values['debilidades']:
                    print(root.value)
                    break
            recorrer(root.right)
    print('Débiles frente a', nombre, '(' + ', '.join(tipos_ataque) + '):')
    recorrer(arbol.root)

# Recorre los grupos de tipos y muestra cuántos nombres contiene cada uno. Un Pokémon de dos tipos
# figura en ambos grupos.
def mostrar_tipos_y_cantidad(arbol):
    def recorrer(root):
        if root is not None:
            recorrer(root.left)
            print(root.value, ':', len(root.other_values))
            recorrer(root.right)
    recorrer(arbol.root)

# Recibe el árbol y el campo mega o gigamax. Devuelve cuántos Pokémon tienen ese dato en True.
def contar(arbol, campo):
    def recorrer(root):
        if root is None:
            return 0
        # Contamos primero lo encontrado en las dos ramas. Después sumamos uno si este Pokémon tiene
        # la forma especial pedida.
        cantidad = recorrer(root.left) + recorrer(root.right)
        if root.other_values[campo]:
            cantidad += 1
        return cantidad
    return recorrer(arbol.root)

print('Pokémons cargados:', len(pokemons))

print('\n--- Datos de un Pokémon por número (25) ---')
buscar_por_numero(arbol_numeros, 25)

print('--- Datos por nombre, búsqueda por proximidad ("bul") ---')
buscar_por_proximidad(arbol_nombres, 'bul')

print('--- Datos por nombre, búsqueda por proximidad ("char") ---')
buscar_por_proximidad(arbol_nombres, 'char')

for tipo in ['fantasma', 'fuego', 'acero', 'eléctrico']:
    print('\n--- Pokémons de tipo', tipo, '---')
    nombres_por_tipo(arbol_tipos, tipo)

print('\n--- Listado ascendente por número ---')
listar_ascendente(arbol_numeros)

print('\n--- Listado ascendente por nombre ---')
listar_ascendente(arbol_nombres)

print('\n--- Listado por nivel (por nombre) ---')
arbol_nombres.by_level()

for atacante in ['Jolteon', 'Lycanroc', 'Tyrantrum']:
    print()
    debiles_frente_a(arbol_nombres, atacante)

print('\n--- Tipos y cantidad de Pokémons de cada tipo ---')
mostrar_tipos_y_cantidad(arbol_tipos)

print('\nPokémons con mega evolución:', contar(arbol_nombres, 'mega'))
print('Pokémons con forma gigamax:', contar(arbol_nombres, 'gigamax'))
