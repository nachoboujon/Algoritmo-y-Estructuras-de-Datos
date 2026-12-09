# EJERCICIO
# Preguntas para elegir un superhéroe
#
# PARA QUÉ SIRVE
# Seguir respuestas de sí/no para decidir qué héroe conviene asignar a una misión.
#
# DATOS QUE USA
# Cada lista contiene [pregunta o héroe, respuesta sí, respuesta no]. Las respuestas llevan a
# otras listas.
#
# IDEA PARA ENTENDERLO
# Se empieza en la primera pregunta y se cambia de rama según lo que la persona escribe.
#
# QUÉ VAS A VER
# La intención es terminar en un nombre. ATENCIÓN: el código recibido no reconoce ese momento:
# pregunta también al llegar a un héroe y termina diciendo que no asignó ninguno.
#
# EJEMPLO PARA SEGUIRLO
# Por ejemplo, sí a misión intergaláctica y sí a ir en equipo deberían llevar a Guardianes de la
# Galaxia. La falta de detección del final se señala en el ciclo.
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

arbol_decision = BinaryTree()
# PASO 1. Cada lista tiene tres lugares: [0] es el texto; [1] lleva a sí; [2] lleva a no. None
# significa que esa salida no tiene otro nodo.
arbol_decision.root = ["¿Es la misión intergaláctica?", None, None]

# Armamos la ruta que se sigue al responder sí a la primera pregunta.
arbol_decision.root[1] = ["¿Es necesario ir en equipo?", None, None]
arbol_decision.root[1][1] = ["Guardianes de la Galaxia", None, None]
arbol_decision.root[1][2] = ["Capitana Marvel", None, None]

# Armamos la ruta que se sigue al responder no a la primera pregunta.
arbol_decision.root[2] = ["¿Es una misión de recuperación?", None, None]
arbol_decision.root[2][1] = ["¿Es necesario no ser detectado?", None, None]
arbol_decision.root[2][1][1] = ["Ant-Man", None, None]
arbol_decision.root[2][1][2] = ["Black Widow", None, None]

arbol_decision.root[2][2] = ["¿Es una misión de destrucción?", None, None]
arbol_decision.root[2][2][1] = ["Hulk", None, None]
arbol_decision.root[2][2][2] = ["¿Comandará la misión?", None, None]
arbol_decision.root[2][2][2][1] = ["Capitán América", None, None]
arbol_decision.root[2][2][2][2] = ["Doctor Strange", None, None]

# Estos agregados ponen hijos debajo de nombres de héroes. Esos nombres dejan de ser finales, aunque
# todavía no son preguntas.
arbol_decision.root[2][2][2][1][1] = ["Spider-Man", None, None]
arbol_decision.root[2][2][2][2][1] = ["Thor", None, None]

# PASO 2. Comenzamos en la primera pregunta; nodo_actual indica dónde estamos en cada momento.
nodo_actual = arbol_decision.root

# ERROR PREVIO: falta detenerse cuando se llega a una lista cuyos dos hijos son None. Tal como está,
# el programa pregunta también en el nombre del héroe y luego lo pierde.
while nodo_actual is not None:
    print(nodo_actual[0])
    # Quitamos espacios y pasamos la respuesta a minúsculas para aceptar, por ejemplo, " SÍ ". La
    # tilde sigue siendo necesaria.
    respuesta = input("Respuesta (sí/no): ").strip().lower()
    if respuesta == 'sí':
        # Seguimos la salida del sí. La siguiente vuelta mostrará el texto de ese nuevo nodo.
        nodo_actual = nodo_actual[1]
    elif respuesta == 'no':
        # Seguimos la salida del no.
        nodo_actual = nodo_actual[2]
    else:
        print("Respuesta no válida. Por favor ingresa 'sí' o 'no'.")
        continue

# La intención era mostrar aquí el héroe final. Pero el ciclo anterior sólo termina cuando
# nodo_actual es None; por eso esta rama no se alcanza.
if nodo_actual is not None:
    print(f"Superhéroe asignado para la misión: {nodo_actual[0]}")
else:
    print("No se ha asignado ningún superhéroe para la misión.")
