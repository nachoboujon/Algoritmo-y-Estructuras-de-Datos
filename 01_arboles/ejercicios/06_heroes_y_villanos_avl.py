# EJERCICIO
# Consultar héroes y villanos
#
# PARA QUÉ SIRVE
# Guardar personajes por nombre para listarlos, buscarlos, corregir un nombre y separarlos en dos
# grupos.
#
# DATOS QUE USA
# PERSONAJES tiene parejas (nombre, es_villano). True significa villano y False significa héroe.
#
# IDEA PARA ENTENDERLO
# El nombre decide dónde se guarda cada registro en el árbol. AVL significa que el árbol acomoda
# sus ramas para que las búsquedas no tengan que recorrer una cadena demasiado larga.
#
# QUÉ VAS A VER
# Se muestran villanos, héroes con C, cantidad de héroes y dos árboles separados. También se
# cambia Dr. Strange por Doctor Strange.
#
# EJEMPLO PARA SEGUIRLO
# Buscar "strange" encuentra Dr. Strange porque comprueba una parte del nombre, sin distinguir
# mayúsculas.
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

from arbol_avl_catalogos import BinaryTree

class ArbolMCU(BinaryTree):
    """
    Árbol AVL de tree.py. Cada nodo guarda el nombre (clave) y
    other_values = {'is_villain': bool}  ->  True = villano, False = héroe
    (es la misma convención que usan inorden_villain, postorden_hero, etc. de tree.py).
    """

    # Recibe el nombre y la información del personaje o criatura. Prepara su ficha y la agrega al
    # árbol para consultarla después.
    def cargar(self, nombre, es_villano):
        # El nombre sirve para ordenar. Junto a él guardamos si el personaje es villano para poder
        # filtrar después.
        self.insert_node(nombre, {'is_villain': es_villano})

    # Muestra sólo los villanos de A a Z. Primero visita nombres anteriores, después comprueba el
    # personaje actual y luego los posteriores.
    def inorden_villain(self):
        def recorrer(root):
            if root is not None:
                recorrer(root.left)
                # Sólo imprimimos si la ficha indica villano. Los héroes se recorren igualmente,
                # pero no se muestran en esta consulta.
                if root.other_values['is_villain']:
                    print(root.value)
                recorrer(root.right)
        recorrer(self.root)

    # Recibe un fragmento, por ejemplo "strange". Revisa los nombres sin distinguir mayúsculas y
    # devuelve la lista de nombres que lo contienen.
    def buscar_por_proximidad(self, texto):
        encontrados = []

        def recorrer(root):
            if root is not None:
                recorrer(root.left)
                # Comparamos en minúsculas: "strange" coincide con "Dr. Strange". Usamos in porque
                # puede aparecer en cualquier parte del nombre.
                if texto.lower() in root.value.lower():
                    encontrados.append(root.value)
                recorrer(root.right)
        recorrer(self.root)
        return encontrados

    # Recibe nombre actual y nombre nuevo. Devuelve True si pudo cambiarlo y False si el anterior no
    # existía. Conserva la ficha del personaje.
    def modificar_nombre(self, nombre_actual, nombre_nuevo):
        # No cambiamos el nombre en su lugar: eso podría romper el orden. Primero quitamos el
        # registro y luego lo insertamos con el nuevo nombre.
        nombre, datos = self.delete_node(nombre_actual)
        if nombre is not None:
            self.insert_node(nombre_nuevo, datos)
            return True
        return False

    # Devuelve dos árboles nuevos: el primero contiene sólo héroes y el segundo sólo villanos. El
    # árbol original se conserva.
    def generar_bosque(self):
        heroes = ArbolMCU()
        villanos = ArbolMCU()

        def recorrer(root):
            if root is not None:
                recorrer(root.left)
                # Elegimos en cuál de los dos árboles se copiará el personaje según su ficha.
                destino = villanos if root.other_values['is_villain'] else heroes
                destino.insert_node(root.value, dict(root.other_values))
                recorrer(root.right)
        recorrer(self.root)
        return heroes, villanos

    # Devuelve cuántos personajes hay. Cada nodo aporta uno y cada rama vacía aporta cero.
    def contar_nodos(self):
        def contar(root):
            if root is None:
                return 0
            # Contamos los de la izquierda, sumamos este personaje y contamos los de la derecha. Una
            # rama vacía devuelve 0.
            return contar(root.left) + 1 + contar(root.right)
        return contar(self.root)

    # Muestra todos los nombres de A a Z, aprovechando el orden que ya tiene el árbol.
    def listar_alfabetico(self):
        def recorrer(root):
            if root is not None:
                recorrer(root.left)
                print(root.value)
                recorrer(root.right)
        recorrer(self.root)

# DATOS DEL EJEMPLO. En cada pareja, False marca héroe y True marca villano. Dr. Strange está
# escrito así a propósito para corregirlo más abajo.
PERSONAJES = [
    ('Iron Man', False), ('Captain America', False), ('Thor', False), ('Hulk', False),
    ('Black Widow', False), ('Hawkeye', False), ('Spider-Man', False), ('Black Panther', False),
    ('Ant-Man', False), ('Wasp', False), ('Captain Marvel', False), ('Scarlet Witch', False),
    ('Vision', False), ('Falcon', False), ('Winter Soldier', False), ('War Machine', False),
    ('Star-Lord', False), ('Gamora', False), ('Drax', False), ('Rocket Raccoon', False),
    ('Groot', False), ('Shang-Chi', False), ('Wong', False),
    ('Dr. Strange', False),
    ('Thanos', True), ('Loki', True), ('Ultron', True), ('Red Skull', True), ('Hela', True),
    ('Killmonger', True), ('Ronan', True), ('Ego', True), ('Vulture', True), ('Mysterio', True),
    ('Kang', True), ('Dormammu', True), ('Kaecilius', True), ('Yellowjacket', True),
    ('Whiplash', True), ('Obadiah Stane', True), ('Mandarin', True), ('Abomination', True),
    ('Ebony Maw', True), ('Zemo', True), ('Malekith', True), ('Crossbones', True),
]

# EJECUCIÓN DEL EJEMPLO. Cargamos los datos y llamamos a las consultas. Al importar este archivo
# desde otro, este bloque no se ejecuta.
if __name__ == '__main__':
    arbol = ArbolMCU()
    for nombre, es_villano in PERSONAJES:
        arbol.cargar(nombre, es_villano)

    print('--- b. Villanos ordenados alfabéticamente ---')
    arbol.inorden_villain()

    print('\n--- c. Superhéroes que empiezan con C ---')
    arbol.inorden_hero_star_with('C')

    print('\n--- d. Cantidad de superhéroes ---')
    print(arbol.count_heroes())

    print('\n--- e. Búsqueda por proximidad "strange" ---')
    # Buscamos el nombre incompleto y reemplazamos cada coincidencia por Doctor Strange.
    for nombre in arbol.buscar_por_proximidad('strange'):
        print('encontrado:', nombre)
        arbol.modificar_nombre(nombre, 'Doctor Strange')
    print('después de corregir:', arbol.buscar_por_proximidad('strange'))

    print('\n--- f. Superhéroes en orden descendente ---')
    arbol.postorden_hero()

    print('\n--- g. Bosque ---')
    # La función devuelve dos árboles separados; guardamos cada uno para contarlo y mostrarlo por su
    # cuenta.
    heroes, villanos = arbol.generar_bosque()
    print('Nodos del árbol de héroes:', heroes.contar_nodos())
    print('Nodos del árbol de villanos:', villanos.contar_nodos())
    print('\nHéroes (A-Z):')
    heroes.listar_alfabetico()
    print('\nVillanos (A-Z):')
    villanos.listar_alfabetico()
