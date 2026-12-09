# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/ejercicio_5.Arbol.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Organiza héroes y villanos en un árbol AVL por nombre.
# Origen: ejercicio_5.Arbol.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga BinaryTree desde tree para reutilizar sus operaciones.
# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from arbol_avl_catalogos import BinaryTree


# Agrega consultas de héroes y villanos a las operaciones heredadas del árbol.
class ArbolMCU(BinaryTree):
    """
    Árbol AVL de tree.py. Cada nodo guarda el nombre (clave) y
    other_values = {'is_villain': bool}  ->  True = villano, False = héroe
    (es la misma convención que usan inorden_villain, postorden_hero, etc. de tree.py).
    """

    # Prepara los datos del registro y los inserta en el árbol con su clave.
    def cargar(self, nombre, es_villano):
        # Inserta la clave nombre y, si se indica, conserva sus datos asociados en el árbol.
        self.insert_node(nombre, {'is_villain': es_villano})

    # b. villanos ordenados alfabéticamente (inorden).
    # Filtra villanos durante el recorrido inorden; la versión base original no llama al auxiliar.
    def inorden_villain(self):
        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Ejecuta esta rama cuando se cumple: root.other_values['is_villain'].
                if root.other_values['is_villain']:
                    print(root.value)
                recorrer(root.right)
        recorrer(self.root)

    # c, d y f se resuelven con los métodos que ya están en tree.py:
    #   inorden_hero_star_with('C')  -> héroes que empiezan con C
    #   count_heroes()               -> cantidad de héroes
    #   postorden_hero()             -> héroes en orden descendente (derecha - raíz - izquierda)

    # e. búsqueda por proximidad: devuelve los nombres que contienen el texto
    # Recorre todos los nombres y encuentra los que contienen el fragmento sin distinguir mayúsculas.
    # Parámetro texto: cadena de entrada cuyos caracteres se contarán.
    def buscar_por_proximidad(self, texto):
        # Inicializa encontrados como lista vacía para acumular elementos.
        # Guarda en encontrados una lista vacía.
        encontrados = []

        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Ejecuta esta rama cuando se cumple: texto.lower() in root.value.lower().
                if texto.lower() in root.value.lower():
                    # Agrega root.value al final de encontrados.
                    encontrados.append(root.value)
                recorrer(root.right)
        recorrer(self.root)
        # Entrega a quien llamó la función encontrados.
        return encontrados

    # e. como el nombre es la clave del árbol, cambiarlo implica eliminar el nodo y volver a insertarlo
    # Cambia una clave eliminando el nodo anterior y reinsertando sus datos con el nombre nuevo.
    def modificar_nombre(self, nombre_actual, nombre_nuevo):
        # Desempaqueta el resultado en nombre, datos, respetando ese mismo orden.
        nombre, datos = self.delete_node(nombre_actual)
        # Continúa sólo si nombre contiene un dato o nodo existente.
        if nombre is not None:
            # Inserta la clave nombre_nuevo y, si se indica, conserva sus datos asociados en el árbol.
            self.insert_node(nombre_nuevo, datos)
            # Entrega a quien llamó la función True, para activar esta condición.
            return True
        # Entrega a quien llamó la función False, para desactivar esta condición.
        return False

    # g. bosque: un árbol con los héroes y otro con los villanos
    # Separa los registros en dos árboles: uno de héroes y otro de villanos.
    def generar_bosque(self):
        # Guarda en heroes el resultado de ArbolMCU con los argumentos indicados.
        heroes = ArbolMCU()
        # Guarda en villanos el resultado de ArbolMCU con los argumentos indicados.
        villanos = ArbolMCU()

        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Guarda en destino una de dos alternativas, según se cumpla
                # root.other_values['is_villain'].
                destino = villanos if root.other_values['is_villain'] else heroes
                # Inserta la clave root.value y, si se indica, conserva sus datos asociados en el árbol.
                destino.insert_node(root.value, dict(root.other_values))
                recorrer(root.right)
        recorrer(self.root)
        # Devuelve juntos, en este orden: heroes, villanos.
        return heroes, villanos

    # g.I
    # Suma uno por cada nodo mediante recursividad; un subárbol vacío aporta cero.
    def contar_nodos(self):
        # Suma los registros cuyo campo booleano cumple la condición; en un árbol vacío devuelve cero.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def contar(root):
            # Caso base: el subárbol vacío detiene esta rama de la recursión.
            # Si root no existe, aplica el caso vacío o el final de esta búsqueda.
            if root is None:
                # Entrega a quien llamó la función 0.
                return 0
            # Entrega a quien llamó la función el cálculo contar(root.left) + 1 + contar(root.right).
            return contar(root.left) + 1 + contar(root.right)
        # Entrega a quien llamó la función el resultado de contar con los argumentos indicados.
        return contar(self.root)

    # g.II
    # Recorre izquierda, raíz y derecha para imprimir los nombres en orden ascendente.
    def listar_alfabetico(self):
        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                print(root.value)
                recorrer(root.right)
        recorrer(self.root)


# Datos de entrada: registros que se cargarán o consultarán en el ejercicio.
# Guarda en PERSONAJES una lista con los datos iniciales de este bloque.
PERSONAJES = [
    # héroes
    ('Iron Man', False), ('Captain America', False), ('Thor', False), ('Hulk', False),
    ('Black Widow', False), ('Hawkeye', False), ('Spider-Man', False), ('Black Panther', False),
    ('Ant-Man', False), ('Wasp', False), ('Captain Marvel', False), ('Scarlet Witch', False),
    ('Vision', False), ('Falcon', False), ('Winter Soldier', False), ('War Machine', False),
    ('Star-Lord', False), ('Gamora', False), ('Drax', False), ('Rocket Raccoon', False),
    ('Groot', False), ('Shang-Chi', False), ('Wong', False),
    ('Dr. Strange', False),          # <- mal cargado a propósito (punto e)
    # villanos
    ('Thanos', True), ('Loki', True), ('Ultron', True), ('Red Skull', True), ('Hela', True),
    ('Killmonger', True), ('Ronan', True), ('Ego', True), ('Vulture', True), ('Mysterio', True),
    ('Kang', True), ('Dormammu', True), ('Kaecilius', True), ('Yellowjacket', True),
    ('Whiplash', True), ('Obadiah Stane', True), ('Mandarin', True), ('Abomination', True),
    ('Ebony Maw', True), ('Zemo', True), ('Malekith', True), ('Crossbones', True),
]


# Programa principal: estas instrucciones se ejecutan al abrir este archivo como programa.
# Ejecuta la demostración sólo cuando este archivo se abre como programa principal.
if __name__ == '__main__':
    # Guarda en arbol el resultado de ArbolMCU con los argumentos indicados.
    arbol = ArbolMCU()
    # Recorre PERSONAJES; en cada vuelta guarda el elemento en (nombre, es_villano).
    # Recorre PERSONAJES; en cada vuelta (nombre, es_villano) recibe el elemento correspondiente.
    for nombre, es_villano in PERSONAJES:
        arbol.cargar(nombre, es_villano)

    print('--- b. Villanos ordenados alfabéticamente ---')
    arbol.inorden_villain()

    print('\n--- c. Superhéroes que empiezan con C ---')
    arbol.inorden_hero_star_with('C')

    print('\n--- d. Cantidad de superhéroes ---')
    print(arbol.count_heroes())

    print('\n--- e. Búsqueda por proximidad "strange" ---')
    # Recorre las posiciones indicadas por arbol.buscar_por_proximidad('strange').
    # Recorre arbol.buscar_por_proximidad('strange'); en cada vuelta nombre recibe el elemento
    # correspondiente.
    for nombre in arbol.buscar_por_proximidad('strange'):
        print('encontrado:', nombre)
        arbol.modificar_nombre(nombre, 'Doctor Strange')
    print('después de corregir:', arbol.buscar_por_proximidad('strange'))

    print('\n--- f. Superhéroes en orden descendente ---')
    arbol.postorden_hero()

    print('\n--- g. Bosque ---')
    # Desempaqueta el resultado en heroes, villanos, respetando ese mismo orden.
    heroes, villanos = arbol.generar_bosque()
    print('Nodos del árbol de héroes:', heroes.contar_nodos())
    print('Nodos del árbol de villanos:', villanos.contar_nodos())
    print('\nHéroes (A-Z):')
    heroes.listar_alfabetico()
    print('\nVillanos (A-Z):')
    villanos.listar_alfabetico()
