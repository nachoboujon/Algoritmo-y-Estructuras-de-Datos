# EJERCICIO
# Un árbol para resolver una cuenta
#
# PARA QUÉ SIRVE
# Representar una operación matemática con números en las hojas y operadores en los nodos que los
# unen.
#
# DATOS QUE USA
# La entrada es "3 5 + 2 *". Es una forma de escribir (3 + 5) * 2: el operador se escribe después
# de sus dos números.
#
# IDEA PARA ENTENDERLO
# Una pila guarda resultados pendientes. Al encontrar + se unen 3 y 5; al encontrar * se une ese
# resultado con 2.
#
# QUÉ VAS A VER
# El resultado que se quiere calcular es 16. ATENCIÓN: este código recibido falla antes de
# construir el árbol, al intentar usar self.__Node. El comentario junto a esa línea explica por
# qué.
#
# EJEMPLO PARA SEGUIRLO
# Este archivo sirve para estudiar la idea, pero el ejemplo todavía necesita corregir cómo crea
# sus nodos.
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

from arbol_binario import BinaryTree

class ExpressionTree(BinaryTree):
    # Al crear el objeto, prepara un árbol vacío y enseguida intenta construir la cuenta recibida.
    def __init__(self, expression):
        super().__init__()
        self.build_tree(expression)

    # Recibe la cuenta escrita en orden posfijo. Debería construir su árbol combinando los operandos
    # que guarda en la pila.
    def build_tree(self, expression):
        # PASO 1. Separamos la cuenta por espacios: obtenemos 3, 5, +, 2 y *.
        tokens = expression.split()
        # La pila guarda los árboles pequeños que todavía falta combinar. El último agregado es el
        # primero que se retira.
        stack = []

        for token in tokens:
            if token.isdigit():
                # ERROR PREVIO: la intención es crear una hoja para el número. Pero __Node pertenece
                # de forma privada a BinaryTree y esta subclase no puede usarlo así. Aquí se detiene
                # el ejemplo.
                stack.append(self.__Node(int(token)))
            else:
                # PASO 2. Ante un operador sacamos dos árboles. El primero es el operando derecho;
                # el segundo es el izquierdo. Esto importa especialmente para restas y divisiones.
                right = stack.pop()
                left = stack.pop()
                # El operador queda arriba de los dos operandos. Luego se guarda ese árbol combinado
                # para usarlo en la siguiente operación.
                new_node = self.__Node(token, left, right)
                stack.append(new_node)

        # Si la expresión está bien formada, queda un solo árbol: representa la cuenta completa.
        self.root = stack.pop()

expresion = "3 5 + 2 *"
arbol_expresion = ExpressionTree(expresion)

barrido_postorden = []

# Recibe un nodo. Primero visita sus dos hijos y al final guarda su propio valor; así el operador
# queda después de sus operandos.
def postorden(node):
    if node is not None:
        # Para recuperar la escritura posfija, primero leemos ambos operandos y recién después su
        # operador.
        postorden(node.left)
        postorden(node.right)
        barrido_postorden.append(node.value)

postorden(arbol_expresion.root)
print(f"Postorden (orden correcto de evaluación): {' '.join(map(str, barrido_postorden))}")

# Recibe un nodo de expresión. Si contiene un número, lo devuelve; si contiene un signo, resuelve
# ambos lados y hace esa cuenta.
def evaluar(node):
    if node is None:
        return 0
    # Un número ya es un resultado: no hay una cuenta más pequeña que resolver debajo de él.
    if isinstance(node.value, int):
        return node.value
    # Resolvemos primero la cuenta de cada lado. Después aplicamos el signo del nodo actual a esos
    # dos resultados.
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
