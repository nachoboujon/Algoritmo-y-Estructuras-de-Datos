# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Árbol de expresión a partir de notación posfija.
# Origen: codigo/arbol/arbol_2.py
#
# Objetivo: La pila reúne operandos y operadores; un recorrido posorden reconstruye la expresión y
# la recursión permite evaluarla. El acceso original al nodo privado impide ejecutar el ejemplo
# completo.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from arbol_binario import BinaryTree

# Suponiendo que tenemos la clase BinaryTree previamente definida, la utilizaremos aquí.
# Especializa BinaryTree para operadores y operandos; la posición de los hijos determina el orden de
# las operaciones.
class ExpressionTree(BinaryTree):
    # Inicializa la clase base y construye el árbol de la expresión posfija recibida.
    def __init__(self, expression):
        super().__init__()  # Inicializar el árbol binario
        self.build_tree(expression)  # Construir el árbol a partir de la expresión

    # Lee tokens posfijos separados por espacios. Apila hojas numéricas y une dos operandos al
    # encontrar cada operador.
    def build_tree(self, expression):
        # La expresión de ejemplo es posfija: primero aparecen los operandos y después el operador
        # que los combina.
        tokens = expression.split()  # Separar la expresión en tokens
        stack = []  # Pila para construir el árbol

        for token in tokens:
            if token.isdigit():  # Si el token es un número
                # ERROR PREVIO: __Node es privado de BinaryTree; en esta subclase self.__Node busca
                # _ExpressionTree__Node y produce AttributeError.
                stack.append(self.__Node(int(token)))  # Crear un nodo hoja
            else:  # Si el token es un operador
                # El primer elemento extraído es el operando derecho; invertir este orden cambiaría
                # las restas y divisiones.
                right = stack.pop()  # Sacar el operando derecho
                left = stack.pop()  # Sacar el operando izquierdo
                # Crear un nodo para el operador con los dos operandos como hijos
                # Este acceso también necesita resolver el nodo privado de la clase base antes de
                # poder construir operadores.
                new_node = self.__Node(token, left, right)
                stack.append(new_node)  # Agregar el nodo operador a la pila

        # Si la expresión es válida queda exactamente un árbol. El original no valida expresiones
        # incompletas.
        self.root = stack.pop()  # La raíz del árbol es el último nodo en la pila

# Ejemplo de uso
expresion = "3 5 + 2 *"  # (3 + 5) * 2
arbol_expresion = ExpressionTree(expresion)

# a. Determinar cuál de los barridos muestra la expresión en el orden correcto
barrido_postorden = []

# Hacer un recorrido en postorden para mostrar la expresión en el orden correcto
# Recorre izquierda, derecha, raíz y agrega cada valor a barrido_postorden. Aquí sí se implementa el
# posorden convencional.
def postorden(node):
    if node is not None:
        postorden(node.left)
        postorden(node.right)
        barrido_postorden.append(node.value)

postorden(arbol_expresion.root)
print(f"Postorden (orden correcto de evaluación): {' '.join(map(str, barrido_postorden))}")

# b. Resolver la expresión matemática y mostrar el resultado
# Devuelve el resultado de evaluar recursivamente los operandos y aplicar +, -, * o /. Los enteros
# son los casos base.
def evaluar(node):
    if node is None:
        return 0
    if isinstance(node.value, int):  # Si es un número
        return node.value
    # Si es un operador, se evalúan los hijos
    left_value = evaluar(node.left)
    right_value = evaluar(node.right)
    if node.value == '+':
        return left_value + right_value
    elif node.value == '-':
        return left_value - right_value
    elif node.value == '*':
        return left_value * right_value
    elif node.value == '/':
        return left_value / right_value
    else:
        raise ValueError(f"Operador no soportado: {node.value}")

resultado = evaluar(arbol_expresion.root)
print(f"Resultado de la expresión: {resultado}")
