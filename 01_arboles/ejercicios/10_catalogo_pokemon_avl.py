# EJERCICIO
# Catálogo Pokémon con número, nombre y tipos
#
# PARA QUÉ SIRVE
# Consultar Pokémon por nombre o tipo y obtener listados ordenados y cantidades.
#
# DATOS QUE USA
# pokemones es un diccionario: la clave es el número y la ficha contiene nombre, tipos y nivel. Un
# Pokémon puede tener dos tipos.
#
# IDEA PARA ENTENDERLO
# Se crean tres árboles para organizar los mismos registros por nombre, número o tipo. Varias
# consultas del ejemplo, sin embargo, trabajan directamente con el diccionario.
#
# QUÉ VAS A VER
# Se muestran nombres que empiezan con D, grupos por tipo, listados y conteos. Lycanroc y
# Tyrantrum no están cargados y esta versión no avisa cuando faltan.
#
# EJEMPLO PARA SEGUIRLO
# La búsqueda de esta versión es por comienzo del nombre: D encuentra nombres que empiezan con D,
# no nombres que tengan d en cualquier lugar.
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

from arbol_avl import BinaryTree

# PASO 1. Datos del catálogo. El número identifica la ficha y los tipos se guardan en una lista
# porque puede haber más de uno.
pokemones = {
    1: {"nombre": "Bulbasaur", "tipo": ["Planta", "Veneno"], "nivel": 5},
    2: {"nombre": "Ivysaur", "tipo": ["Planta", "Veneno"], "nivel": 16},
    3: {"nombre": "Venusaur", "tipo": ["Planta", "Veneno"], "nivel": 32},
    4: {"nombre": "Charmander", "tipo": ["Fuego"], "nivel": 5},
    5: {"nombre": "Charmeleon", "tipo": ["Fuego"], "nivel": 16},
    6: {"nombre": "Charizard", "tipo": ["Fuego", "Volador"], "nivel": 36},
    7: {"nombre": "Squirtle", "tipo": ["Agua"], "nivel": 5},
    8: {"nombre": "Wartortle", "tipo": ["Agua"], "nivel": 16},
    9: {"nombre": "Blastoise", "tipo": ["Agua"], "nivel": 36},
    25: {"nombre": "Pikachu", "tipo": ["Eléctrico"], "nivel": 5},
    26: {"nombre": "Raichu", "tipo": ["Eléctrico"], "nivel": 26},
    133: {"nombre": "Eevee", "tipo": ["Normal"], "nivel": 5},
    134: {"nombre": "Vaporeon", "tipo": ["Agua"], "nivel": 20},
    135: {"nombre": "Jolteon", "tipo": ["Eléctrico"], "nivel": 20},
    136: {"nombre": "Flareon", "tipo": ["Fuego"], "nivel": 20},

    152: {"nombre": "Chikorita", "tipo": ["Planta"], "nivel": 5},
    155: {"nombre": "Cyndaquil", "tipo": ["Fuego"], "nivel": 5},
    158: {"nombre": "Totodile", "tipo": ["Agua"], "nivel": 5},

    252: {"nombre": "Treecko", "tipo": ["Planta"], "nivel": 5},
    255: {"nombre": "Torchic", "tipo": ["Fuego"], "nivel": 5},
    258: {"nombre": "Mudkip", "tipo": ["Agua"], "nivel": 5},

    387: {"nombre": "Turtwig", "tipo": ["Planta"], "nivel": 5},
    390: {"nombre": "Chimchar", "tipo": ["Fuego"], "nivel": 5},
    393: {"nombre": "Piplup", "tipo": ["Agua"], "nivel": 5},

    495: {"nombre": "Snivy", "tipo": ["Planta"], "nivel": 5},
    498: {"nombre": "Tepig", "tipo": ["Fuego"], "nivel": 5},
    501: {"nombre": "Oshawott", "tipo": ["Agua"], "nivel": 5},

    650: {"nombre": "Chespin", "tipo": ["Planta"], "nivel": 5},
    653: {"nombre": "Fennekin", "tipo": ["Fuego"], "nivel": 5},
    656: {"nombre": "Froakie", "tipo": ["Agua"], "nivel": 5},

    722: {"nombre": "Rowlet", "tipo": ["Planta", "Volador"], "nivel": 5},
    725: {"nombre": "Litten", "tipo": ["Fuego"], "nivel": 5},
    728: {"nombre": "Popplio", "tipo": ["Agua"], "nivel": 5},

    810: {"nombre": "Grookey", "tipo": ["Planta"], "nivel": 5},
    813: {"nombre": "Scorbunny", "tipo": ["Fuego"], "nivel": 5},
    816: {"nombre": "Sobble", "tipo": ["Agua"], "nivel": 5},
    880: {"nombre": "Dracozolt", "tipo": ["Eléctrico", "Dragón"], "nivel": 40},
    881: {"nombre": "Arctozolt", "tipo": ["Eléctrico", "Hielo"], "nivel": 40},
    882: {"nombre": "Dracovish", "tipo": ["Agua", "Dragón"], "nivel": 40},
    883: {"nombre": "Arctovish", "tipo": ["Agua", "Hielo"], "nivel": 40}
}

# PASO 2. Organizamos los mismos registros de tres maneras: por nombre, por número y por cada tipo.
arbol_nombre = BinaryTree()
arbol_numero = BinaryTree()
arbol_tipo = BinaryTree()

for numero, datos in pokemones.items():
    arbol_nombre.insert_node(datos["nombre"], datos)
    arbol_numero.insert_node(numero, datos)
    # Este ciclo trabaja con los tipos del Pokémon actual. Si tiene dos, ambos se procesan por
    # separado.
    for tipo in datos["tipo"]:
        arbol_tipo.insert_node(tipo, datos)

# Recibe el comienzo de un nombre, por ejemplo D. Muestra las fichas cuyos nombres empiezan así,
# usando la consulta del árbol.
def mostrar_pokemons_por_proximidad(nombre_parcial):
    # La función del árbol usa startswith: busca nombres que empiezan con el texto. El mensaje
    # "contienen" de abajo es más amplio de lo que hace el código.
    pokemons_encontrados = arbol_nombre.proximity_search(nombre_parcial)
    if pokemons_encontrados:
        print(f"\nPokémons que contienen '{nombre_parcial}':")
        for pokemon in pokemons_encontrados:
            tipos = ""
            for tipo in pokemon["tipo"]:
                tipos += tipo + ", "
            # Durante el armado agregamos ", " después de cada tipo. Este corte quita esos dos
            # últimos caracteres para no dejar una coma al final.
            tipos = tipos[:-2]
            print(f"Nombre: {pokemon['nombre']}, Tipo: {tipos}, Nivel: {pokemon['nivel']}")

mostrar_pokemons_por_proximidad("D")

# Recibe un tipo, como Agua. Revisa las fichas del diccionario y muestra los nombres que incluyen
# ese tipo.
def mostrar_pokemons_por_tipo(tipo_especifico):
    print(f"\nPokémons de tipo '{tipo_especifico}':")
    # Esta consulta revisa las fichas del diccionario original, no el árbol de tipos.
    for datos in pokemones.values():
        if tipo_especifico in datos["tipo"]:
            print(datos["nombre"])

mostrar_pokemons_por_tipo("Agua")
mostrar_pokemons_por_tipo("Planta")
mostrar_pokemons_por_tipo("Eléctrico")
mostrar_pokemons_por_tipo("Fuego")

# Recibe una ficha y devuelve sólo su nombre. sorted usa ese texto para decidir qué ficha va
# primero.
def ordenar_por_nombre(pokemon):
    return pokemon["nombre"]

# Muestra dos listados del diccionario original: primero por número y después por nombre. No utiliza
# el recorrido de los árboles.
def listado_pokemons_ordenado():
    print("\nListado de Pokémons en orden ascendente por número:")
    # Ordenamos las claves numéricas y consultamos la ficha de cada una para mostrar los Pokémon por
    # número.
    for numero in sorted(pokemones.keys()):
        print(f"Número: {numero}, Nombre: {pokemones[numero]['nombre']}")

    print("\nListado de Pokémons en orden ascendente por nombre:")
    # Ahora ordenamos las fichas por su campo nombre. La variable nombre contiene aquí una ficha
    # completa, no sólo texto.
    for nombre in sorted(pokemones.values(), key=ordenar_por_nombre):
        print(f"Nombre: {nombre['nombre']}, Nivel: {nombre['nivel']}")

listado_pokemons_ordenado()

# Recibe una lista de nombres. Busca cada uno en el catálogo y muestra su ficha si existe; los
# ausentes se omiten sin aviso.
def mostrar_datos_pokemons_especificos(nombres):
    print("\nDatos de los Pokémons específicos:")
    for nombre in nombres:
        for datos in pokemones.values():
            if datos["nombre"] == nombre:
                tipos = ""
                for tipo in datos["tipo"]:
                    tipos += tipo + ", "
                tipos = tipos[:-2]
                print(f"Nombre: {datos['nombre']}, Tipo: {tipos}, Nivel: {datos['nivel']}")

# Si un nombre pedido no está cargado, esta función no muestra ningún aviso; por eso Lycanroc y
# Tyrantrum no aparecen.
mostrar_datos_pokemons_especificos(["Jolteon", "Lycanroc", "Tyrantrum"])

# Cuenta cuántas fichas incluyen Eléctrico y cuántas incluyen Acero. Un Pokémon de dos tipos cuenta
# para cada grupo que corresponda.
def contar_pokemons_por_tipo():
    # Cada ficha del tipo buscado aporta 1. sum suma esas unidades para obtener la cantidad, aunque
    # el Pokémon tenga también otro tipo.
    contador_electrico = sum(1 for datos in pokemones.values() if "Eléctrico" in datos["tipo"])
    contador_acero = sum(1 for datos in pokemones.values() if "Acero" in datos["tipo"])

    print(f"\nNúmero de Pokémons de tipo Eléctrico: {contador_electrico}")
    print(f"Número de Pokémons de tipo Acero: {contador_acero}")

contar_pokemons_por_tipo()
