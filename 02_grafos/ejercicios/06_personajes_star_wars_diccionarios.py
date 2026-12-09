# EJERCICIO
# Personajes y episodios compartidos
#
# PARA QUÉ SIRVE
# Representar relaciones entre personajes y encontrar qué pareja comparte más episodios.
#
# DATOS QUE USA
# Cada personaje es un punto. El peso de una conexión es la cantidad de episodios compartidos.
#
# IDEA PARA ENTENDERLO
# Primero se cargan los personajes y sus relaciones; luego se obtiene un bosque mínimo y se
# revisan las conexiones para hallar el mayor peso.
#
# QUÉ VAS A VER
# Se muestra si Yoda aparece en el bosque y el número máximo de episodios con una pareja que lo
# alcanza.
#
# EJEMPLO PARA SEGUIRLO
# Hay nombres en conexiones que no se cargaron como puntos (Finn, Poe Dameron y Obi-Wan Kenobi).
# Esas conexiones se omiten en esta versión.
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

grafo_star_wars = Graph(dirigido=False)

# PASO 1. Sólo estos nombres se crean como puntos de la red. Una conexión con un nombre ausente se
# ignora.
personajes = [
    'Luke Skywalker', 'Darth Vader', 'Yoda', 'Boba Fett', 'C-3PO',
    'Leia Organa', 'Rey', 'Kylo Ren', 'Chewbacca', 'Han Solo', 'R2-D2', 'BB-8'
]

for personaje in personajes:
    grafo_star_wars.insert_vertice(personaje)

# Cada peso cuenta episodios compartidos por los dos personajes, no kilómetros ni cantidad de pasos.
grafo_star_wars.insert_arista("Luke Skywalker", "Leia Organa", 5)
grafo_star_wars.insert_arista("Darth Vader", "Leia Organa", 4)
grafo_star_wars.insert_arista("Leia Organa", "Han Solo", 5)
grafo_star_wars.insert_arista("Han Solo", "Boba Fett", 2)
grafo_star_wars.insert_arista("Yoda", "Luke Skywalker", 2)
# Finn no está en personajes. Esta llamada no crea una conexión válida: habría que cargar el
# personaje antes.
grafo_star_wars.insert_arista("Rey", "Finn", 2)
grafo_star_wars.insert_arista("Rey", "Poe Dameron", 3)
grafo_star_wars.insert_arista("Chewbacca", "Han Solo", 6)
grafo_star_wars.insert_arista("BB-8", "Poe Dameron", 3)
grafo_star_wars.insert_arista("C-3PO", "Han Solo", 5)
grafo_star_wars.insert_arista("C-3PO", "Leia Organa", 4)
grafo_star_wars.insert_arista("R2-D2", "C-3PO", 7)
grafo_star_wars.insert_arista("R2-D2", "Leia Organa", 3)
grafo_star_wars.insert_arista("Darth Vader", "Boba Fett", 1)
grafo_star_wars.insert_arista("Boba Fett", "Han Solo", 2)
grafo_star_wars.insert_arista("Kylo Ren", "Rey", 3)
grafo_star_wars.insert_arista("Kylo Ren", "Han Solo", 2)
grafo_star_wars.insert_arista("Yoda", "Obi-Wan Kenobi", 3)
grafo_star_wars.insert_arista("Luke Skywalker", "Obi-Wan Kenobi", 3)

# Obtiene los grupos de conexiones mínimas y devuelve además si alguno menciona a Yoda. El método de
# esta versión no filtra el bosque por origen.
def arbol_expansion_minimo_yoda(graph):
    bosque = graph.kruskal("Yoda")
    # La implementación devuelve grupos escritos como texto. any responde True si al menos uno de
    # esos textos menciona a Yoda.
    contiene_yoda = any("Yoda" in arbol for arbol in bosque)
    return bosque, contiene_yoda

grafo_star_wars.show_graph()

bosque, yoda_presente = arbol_expansion_minimo_yoda(grafo_star_wars)
print("Árbol de expansión mínimo contiene a Yoda:", yoda_presente)

# Devuelve el mayor número de episodios de una conexión. No devuelve los personajes: esa información
# la obtiene la otra consulta.
def max_episodios_compartidos(graph):
    max_peso = 0
    for nodo in graph.elements:
        for arista in nodo['aristas']:
            # Conservamos el mayor peso visto hasta ahora. Cada conexión nueva sólo lo reemplaza si
            # tiene más episodios.
            if arista['peso'] > max_peso:
                max_peso = arista['peso']
    return max_peso

max_peso = max_episodios_compartidos(grafo_star_wars)
print(f"El número máximo de episodios que comparten dos personajes es: {max_peso}")

# Devuelve dos datos: el mayor número de episodios y la pareja de personajes de una conexión que
# tiene ese peso.
def arista_mas_grande(graph):
    max_peso = 0
    nodos = (None, None)

    for nodo in graph.elements:
        for arista in nodo['aristas']:
            if arista['peso'] > max_peso:
                max_peso = arista['peso']
                # Además de la cantidad de episodios, guardamos los dos personajes de esa relación
                # para poder mostrar quiénes son.
                nodos = (nodo['value'], arista['value'])

    return max_peso, nodos

peso_maximo, nodos_conectados = arista_mas_grande(grafo_star_wars)
print(f"La arista más grande tiene un peso de {peso_maximo} y conecta a los nodos: {nodos_conectados[0]} y {nodos_conectados[1]}")
