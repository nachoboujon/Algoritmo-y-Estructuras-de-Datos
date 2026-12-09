# EJERCICIO
# Relacionar maravillas y comparar países
#
# PARA QUÉ SIRVE
# Trabajar con dos grupos de maravillas: arquitectónicas y naturales. Se estudian sus conexiones y
# los países a los que pertenecen.
#
# DATOS QUE USA
# Cada maravilla tiene un nombre y uno o varios países. Las distancias de ejemplo son ficticias.
#
# IDEA PARA ENTENDERLO
# El grafo guarda las conexiones. Los conjuntos eliminan países repetidos y permiten saber cuáles
# aparecen en ambos grupos.
#
# QUÉ VAS A VER
# Se muestran conexiones mínimas, países comunes y países con más de una maravilla de una
# categoría.
#
# EJEMPLO PARA SEGUIRLO
# ATENCIÓN: las dos llamadas a Kruskal devuelven el mismo bosque completo; la implementación
# recibida no filtra por categoría según el punto inicial.
#

# NOMBRES QUE APARECEN EN EL CÓDIGO
# vértice: un punto de la red; arista: una conexión. En inglés aparecen como vertex y edge.
# origin/origen es desde dónde salimos; destination/destino es a dónde queremos llegar.
# weight/peso es el costo de una conexión; el costo de una ruta suma todas las que atraviesa.
#

# PREPARACIÓN. Estas líneas permiten encontrar las clases auxiliares de este tema. No resuelven el
# ejercicio; el trabajo con los datos empieza después de los imports.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))
_sistema.path.insert(0, str(_carpeta_tema / "datos"))

from grafo_diccionarios import Graph

maravillas_grafo = Graph(dirigido=False)

# PASO 1. Cada maravilla tiene nombre y país. Las naturales pueden abarcar varios países, por eso
# algunas guardan una lista.
maravillas_architectonicas = [
    ("Torre Eiffel", "Francia"),
    ("Coliseo", "Italia"),
    ("Gran Muralla China", "China"),
    ("Chichén Itzá", "México"),
    ("Petra", "Jordania"),
    ("Machu Picchu", "Perú"),
    ("Cristo Redentor", "Brasil")
]

maravillas_naturales = [
    ("Amazonas", ["Brasil", "Perú", "Colombia"]),
    ("Bahía de Ha Long", "Vietnam"),
    ("Islas Galápagos", "Ecuador"),
    ("Montañas de la Patagonia", ["Chile", "Argentina"]),
    ("Parque Nacional de Yellowstone", "EE. UU."),
    ("Gran Barrera de Coral", "Australia"),
    ("Desierto de Sahara", "África")
]

for nombre, pais in maravillas_architectonicas:
    maravillas_grafo.insert_vertice(nombre)

for nombre, pais in maravillas_naturales:
    maravillas_grafo.insert_vertice(nombre)

# Estos valores son datos ficticios para practicar el algoritmo; no son distancias geográficas
# reales.
distancias_architectonicas = [
    ("Torre Eiffel", "Coliseo", 1),
    ("Coliseo", "Gran Muralla China", 2),
    ("Gran Muralla China", "Chichén Itzá", 3),
    ("Chichén Itzá", "Petra", 1),
    ("Petra", "Machu Picchu", 2),
    ("Machu Picchu", "Cristo Redentor", 3),
    ("Cristo Redentor", "Torre Eiffel", 4)
]

distancias_naturales = [
    ("Amazonas", "Bahía de Ha Long", 5),
    ("Bahía de Ha Long", "Islas Galápagos", 6),
    ("Islas Galápagos", "Montañas de la Patagonia", 7),
    ("Montañas de la Patagonia", "Parque Nacional de Yellowstone", 8),
    ("Parque Nacional de Yellowstone", "Gran Barrera de Coral", 9),
    ("Gran Barrera de Coral", "Desierto de Sahara", 10),
    ("Desierto de Sahara", "Amazonas", 11)
]

for origen, destino, distancia in distancias_architectonicas:
    maravillas_grafo.insert_arista(origen, destino, distancia)

for origen, destino, distancia in distancias_naturales:
    maravillas_grafo.insert_arista(origen, destino, distancia)

# LIMITACIÓN: el método kruskal de este código no filtra por el origen. Las dos llamadas devuelven
# el bosque completo, aunque los títulos sugieran una categoría por separado.
arbol_expansion_architectonicas = maravillas_grafo.kruskal(maravillas_architectonicas[0][0])
arbol_expansion_naturales = maravillas_grafo.kruskal(maravillas_naturales[0][0])

print("Árbol de expansión mínima de maravillas arquitectónicas:", arbol_expansion_architectonicas)
print("Árbol de expansión mínima de maravillas naturales:", arbol_expansion_naturales)

# PASO 2. Usamos conjuntos para que un país aparezca una sola vez aunque tenga varias maravillas.
paises_architectonicos = set(pais for _, pais in maravillas_architectonicas)
paises_naturales = set()

for _, pais in maravillas_naturales:
    # Si la maravilla tiene varios países, agregamos cada uno por separado. Si tiene uno solo,
    # agregamos ese texto.
    if isinstance(pais, list):
        for p in pais:
            paises_naturales.add(p)
    else:
        paises_naturales.add(pais)

# La intersección conserva sólo países presentes en ambos grupos. Responde quién tiene al menos una
# maravilla de cada categoría.
paises_comunes = paises_architectonicos.intersection(paises_naturales)
if paises_comunes:
    print("Países que tienen maravillas arquitectónicas y naturales:", paises_comunes)
else:
    print("No hay países con maravillas arquitectónicas y naturales.")

from collections import defaultdict

# PASO 3. Ahora sí necesitamos contar repeticiones por país. defaultdict(int) empieza cada contador
# en cero.
pais_count_architectonicas = defaultdict(int)
for _, pais in maravillas_architectonicas:
    pais_count_architectonicas[pais] += 1

pais_count_naturales = defaultdict(int)
for _, pais in maravillas_naturales:
    if isinstance(pais, list):
        for p in pais:
            pais_count_naturales[p] += 1
    else:
        pais_count_naturales[pais] += 1

# Nos quedamos con países cuyo contador supera uno. Se hace la misma consulta para las maravillas
# naturales.
paises_multis_architectonicos = [pais for pais, count in pais_count_architectonicas.items() if count > 1]
paises_multis_naturales = [pais for pais, count in pais_count_naturales.items() if count > 1]

if paises_multis_architectonicos:
    print("Países con más de una maravilla arquitectónica:", paises_multis_architectonicos)
else:
    print("No hay países con más de una maravilla arquitectónica.")

if paises_multis_naturales:
    print("Países con más de una maravilla natural:", paises_multis_naturales)
else:
    print("No hay países con más de una maravilla natural.")
