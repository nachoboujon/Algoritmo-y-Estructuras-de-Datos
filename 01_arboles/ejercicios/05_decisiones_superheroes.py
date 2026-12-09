# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Árbol de decisiones para asignar un superhéroe.
# Origen: codigo/arbol/arbol_13.py
#
# Objetivo: Representa cada nodo mediante [pregunta o nombre, rama sí, rama no]. Es interactivo; la
# lógica original no detecta correctamente las hojas.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from arbol_avl import BinaryTree

# Crear el árbol de decisiones
arbol_decision = BinaryTree()
# Este ejercicio usa listas como nodos; no se pueden aplicar aquí los métodos AVL que esperan
# objetos con .left y .right.
arbol_decision.root = ["¿Es la misión intergaláctica?", None, None]  # Nodo raíz

# Construir el árbol
# Subárbol izquierdo: Sí
arbol_decision.root[1] = ["¿Es necesario ir en equipo?", None, None]
arbol_decision.root[1][1] = ["Guardianes de la Galaxia", None, None]  # Hoja
arbol_decision.root[1][2] = ["Capitana Marvel", None, None]  # Hoja

# Subárbol derecho: No
arbol_decision.root[2] = ["¿Es una misión de recuperación?", None, None]
arbol_decision.root[2][1] = ["¿Es necesario no ser detectado?", None, None]
arbol_decision.root[2][1][1] = ["Ant-Man", None, None]  # Hoja
arbol_decision.root[2][1][2] = ["Black Widow", None, None]  # Hoja

arbol_decision.root[2][2] = ["¿Es una misión de destrucción?", None, None]
arbol_decision.root[2][2][1] = ["Hulk", None, None]  # Hoja
arbol_decision.root[2][2][2] = ["¿Comandará la misión?", None, None]
arbol_decision.root[2][2][2][1] = ["Capitán América", None, None]  # Hoja
arbol_decision.root[2][2][2][2] = ["Doctor Strange", None, None]  # Hoja

# Agregar nodos adicionales
# Al agregar un hijo a este héroe deja de ser una hoja; eso altera el árbol de decisiones original.
arbol_decision.root[2][2][2][1][1] = ["Spider-Man", None, None]  # Hoja
# Este segundo héroe también pasa a ser un nodo interno, aunque su texto sigue siendo un nombre.
arbol_decision.root[2][2][2][2][1] = ["Thor", None, None]  # Hoja

# Lógica para determinar el superhéroe asignado
nodo_actual = arbol_decision.root  # Comienza en la raíz

# Bucle para navegar por el árbol
# ERROR PREVIO: falta detenerse cuando ambos hijos son None. Actualmente se pregunta también en las
# hojas y luego se pierde el héroe.
while nodo_actual is not None:
    print(nodo_actual[0])  # Muestra la pregunta actual
    respuesta = input("Respuesta (sí/no): ").strip().lower()  # Solicita la respuesta al usuario
    # Se acepta literalmente 'sí' con tilde o 'no'; otras respuestas repiten la misma pregunta.
    if respuesta == 'sí':
        nodo_actual = nodo_actual[1]  # Mueve a la izquierda
    elif respuesta == 'no':
        nodo_actual = nodo_actual[2]  # Mueve a la derecha
    else:
        print("Respuesta no válida. Por favor ingresa 'sí' o 'no'.")
        continue  # Vuelve a preguntar si la respuesta es inválida

# Una vez que llega a una hoja, muestra el superhéroe asignado
# Al terminar el while anterior el nodo siempre es None: esta rama de resultado no llega a
# ejecutarse.
if nodo_actual is not None:
    print(f"Superhéroe asignado para la misión: {nodo_actual[0]}")
else:
    print("No se ha asignado ningún superhéroe para la misión.")
