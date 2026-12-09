# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/ejercicio_23.Arbol.py
# Guía y reparaciones: consultar el README del tema y 00_documentacion/ORIGEN_Y_VARIANTES.md en la raíz.
# EXPLICACIÓN EN ESPAÑOL
# Consulta y modifica criaturas mitológicas en un árbol AVL.
# Origen: ejercicio_23.Arbol.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga unicodedata para utilizar sus funciones en este archivo.
# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

import unicodedata

# Carga Queue desde queue_ para reutilizar sus operaciones.
from cola_recorridos import Queue
# Carga BinaryTree desde tree para reutilizar sus operaciones.
from arbol_avl_catalogos import BinaryTree


# Clave de ordenamiento del árbol: nombre sin tildes y en minúsculas.
def clave(nombre):
    """
    Clave de ordenamiento del árbol: nombre sin tildes y en minúsculas.
    Así 'Águila del Cáucaso' queda entre las A y no después de la Z (las tildes
    tienen un código mayor que las letras comunes), y las búsquedas no dependen
    de tildes ni de mayúsculas. El nombre original se guarda en other_values.
    """
    # Guarda en base el resultado de unicodedata.normalize con los argumentos indicados.
    base = unicodedata.normalize('NFD', nombre)
    # Entrega a quien llamó la función el resultado de ''.join((c for c in base if
    # unicodedata.category(c) != 'Mn')).lower con los argumentos indicados.
    return ''.join(c for c in base if unicodedata.category(c) != 'Mn').lower()


# Agrega consultas sobre criaturas, vencedores, descripciones y capturas.
class ArbolCriaturas(BinaryTree):
    """
    Árbol AVL de tree.py. Cada nodo: value = clave(nombre) y
    other_values = {'nombre', 'derrotado_por', 'descripcion', 'capturada'}
    """

    # Prepara los datos del registro y los inserta en el árbol con su clave.
    def cargar(self, nombre, derrotado_por=None):
        # Guarda en datos un diccionario con los campos de este registro.
        datos = {
            'nombre': nombre,
            'derrotado_por': derrotado_por,   # None = no fue derrotada
            'descripcion': '',
            'capturada': None,                # g. quién la capturó (None = nadie)
        }
        # Inserta la clave clave(nombre) y, si se indica, conserva sus datos asociados en el árbol.
        self.insert_node(clave(nombre), datos)

    # a. listado inorden de las criaturas y quién la derrotó
    # Visita izquierda, raíz y derecha para mostrar los registros por clave ascendente.
    def listar_inorden(self):
        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Guarda en datos los datos adicionales asociados a la clave del nodo de root.
                datos = root.other_values
                print(f"{datos['nombre']} -> derrotada por: {datos['derrotado_por'] or 'nadie'}")
                recorrer(root.right)
        recorrer(self.root)

    # b. cargar (o cambiar) la descripción de una criatura
    # Localiza la criatura y actualiza su descripción; devuelve si pudo hacerlo.
    # Parámetro descripcion: texto del pedido, donde también se buscan palabras de prioridad.
    def cargar_descripcion(self, nombre, descripcion):
        # Guarda en nodo el resultado de buscar en self; comprobá si existe antes de usarlo.
        nodo = self.search(clave(nombre))
        # Continúa sólo si nodo contiene un dato o nodo existente.
        if nodo is not None:
            # Actualiza nodo.other_values['descripcion'] con descripcion.
            nodo.other_values['descripcion'] = descripcion
            # Entrega a quien llamó la función True, para activar esta condición.
            return True
        # Entrega a quien llamó la función False, para desactivar esta condición.
        return False

    # c. toda la información de una criatura
    # Busca el registro y presenta sus campos, o avisa si no existe.
    def mostrar_info(self, nombre):
        # Guarda en nodo el resultado de buscar en self; comprobá si existe antes de usarlo.
        nodo = self.search(clave(nombre))
        # Si nodo no existe, aplica el caso vacío o el final de esta búsqueda.
        if nodo is None:
            print(f'{nombre} no está en el árbol')
        else:
            # Guarda en datos los datos adicionales asociados a la clave del nodo de nodo.
            datos = nodo.other_values
            print(f"Criatura: {datos['nombre']}")
            print(f"Derrotada por: {datos['derrotado_por'] or 'nadie'}")
            print(f"Capturada por: {datos['capturada'] or 'nadie'}")
            print(f"Descripción: {datos['descripcion'] or '(sin descripción)'}")

    # d. ranking de héroes/dioses por cantidad de criaturas derrotadas (de mayor a menor)
    # Cuenta derrotas por vencedor y ordena por cantidad descendente y nombre en los empates.
    def ranking_vencedores(self):
        # Guarda en conteo un diccionario vacío para acumular claves y valores.
        conteo = {}

        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Guarda en vencedor el dato de root.other_values ubicado en la posición o clave
                # 'derrotado_por'.
                vencedor = root.other_values['derrotado_por']
                # Continúa sólo si vencedor contiene un dato o nodo existente.
                if vencedor is not None:
                    # Actualiza conteo[vencedor] con el cálculo conteo.get(vencedor, 0) + 1.
                    conteo[vencedor] = conteo.get(vencedor, 0) + 1
                recorrer(root.right)
        recorrer(self.root)
        # Entrega a quien llamó la función una nueva lista ordenada sin cambiar la colección recibida.
        return sorted(conteo.items(), key=lambda par: (-par[1], par[0]))

    # e. criaturas derrotadas por un héroe/dios
    # Recorre el árbol e imprime las criaturas derrotadas por el héroe indicado.
    def listar_derrotadas_por(self, heroe):
        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Ejecuta esta rama cuando se cumple: root.other_values['derrotado_por'] == heroe.
                if root.other_values['derrotado_por'] == heroe:
                    print(root.other_values['nombre'])
                recorrer(root.right)
        recorrer(self.root)

    # f. criaturas que no han sido derrotadas
    # Recorre el árbol e imprime las criaturas sin vencedor registrado.
    def listar_no_derrotadas(self):
        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Si root.other_values['derrotado_por'] no existe, aplica el caso vacío o el final de
                # esta búsqueda.
                if root.other_values['derrotado_por'] is None:
                    print(root.other_values['nombre'])
                recorrer(root.right)
        recorrer(self.root)

    # g y h. registrar quién capturó a la criatura
    # Busca la criatura y registra quién la capturó sin cambiar su vencedor.
    def capturar(self, nombre, captor):
        # Guarda en nodo el resultado de buscar en self; comprobá si existe antes de usarlo.
        nodo = self.search(clave(nombre))
        # Continúa sólo si nodo contiene un dato o nodo existente.
        if nodo is not None:
            # Actualiza nodo.other_values['capturada'] con captor.
            nodo.other_values['capturada'] = captor
            # Entrega a quien llamó la función True, para activar esta condición.
            return True
        # Entrega a quien llamó la función False, para desactivar esta condición.
        return False

    # i. búsqueda por coincidencia (sin importar tildes ni mayúsculas)
    # Normaliza el texto y filtra nombres por coincidencia parcial.
    # Parámetro texto: cadena de entrada cuyos caracteres se contarán.
    def buscar_por_coincidencia(self, texto):
        # Guarda en buscado el resultado de clave con los argumentos indicados.
        buscado = clave(texto)

        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Ejecuta esta rama cuando se cumple: buscado in root.value.
                if buscado in root.value:
                    print(root.other_values['nombre'])
                recorrer(root.right)
        recorrer(self.root)

    # j. eliminar una criatura
    # Busca y elimina el registro pedido; devuelve el resultado de la eliminación.
    def eliminar(self, nombre):
        # Desempaqueta el resultado en valor, _, respetando ese mismo orden.
        valor, _ = self.delete_node(clave(nombre))
        # Entrega a quien llamó la función True o False según se cumpla la comparación valor is not
        # None.
        return valor is not None

    # k. registrar que un héroe/dios derrotó a la criatura
    # Actualiza el campo que identifica al vencedor de la criatura.
    def registrar_derrota(self, nombre, heroe):
        # Guarda en nodo el resultado de buscar en self; comprobá si existe antes de usarlo.
        nodo = self.search(clave(nombre))
        # Continúa sólo si nodo contiene un dato o nodo existente.
        if nodo is not None:
            # Actualiza nodo.other_values['derrotado_por'] con heroe.
            nodo.other_values['derrotado_por'] = heroe
            # Entrega a quien llamó la función True, para activar esta condición.
            return True
        # Entrega a quien llamó la función False, para desactivar esta condición.
        return False

    # l. cambiar el nombre (es la clave del árbol: se elimina el nodo y se vuelve a insertar)
    # Elimina la clave antigua, modifica el nombre y reinserta el registro con la clave nueva.
    def renombrar(self, nombre_actual, nombre_nuevo):
        # Desempaqueta el resultado en valor, datos, respetando ese mismo orden.
        valor, datos = self.delete_node(clave(nombre_actual))
        # Si valor no existe, aplica el caso vacío o el final de esta búsqueda.
        if valor is None:
            # Entrega a quien llamó la función False, para desactivar esta condición.
            return False
        # Actualiza datos['nombre'] con nombre_nuevo.
        datos['nombre'] = nombre_nuevo
        # Inserta la clave clave(nombre_nuevo) y, si se indica, conserva sus datos asociados en el
        # árbol.
        self.insert_node(clave(nombre_nuevo), datos)
        # Entrega a quien llamó la función True, para activar esta condición.
        return True

    # m. listado por nivel (by_level de tree.py imprime la clave, acá se imprime el nombre real)
    # Usa una cola FIFO para mostrar primero la raíz y luego cada nivel del árbol.
    def listar_por_nivel(self):
        # Guarda en pendientes una cola FIFO vacía para procesar los pendientes por orden de llegada.
        pendientes = Queue()
        # Continúa sólo si self.root contiene un dato o nodo existente.
        if self.root is not None:
            # Incorpora el dato a pendientes; se atiende según el orden o la prioridad de esa
            # estructura.
            pendientes.arrive(self.root)
        # Procesa elementos pendientes hasta vaciar la estructura o cumplir el límite del ciclo.
        # Sigue procesando mientras queden nodos pendientes en la estructura auxiliar.
        while pendientes.size() > 0:
            # Guarda en nodo el próximo dato que atiende pendientes según el orden de esa estructura.
            nodo = pendientes.attention()
            print(nodo.other_values['nombre'])
            # Continúa sólo si nodo.left contiene un dato o nodo existente.
            if nodo.left is not None:
                # Incorpora el dato a pendientes; se atiende según el orden o la prioridad de esa
                # estructura.
                pendientes.arrive(nodo.left)
            # Continúa sólo si nodo.right contiene un dato o nodo existente.
            if nodo.right is not None:
                # Incorpora el dato a pendientes; se atiende según el orden o la prioridad de esa
                # estructura.
                pendientes.arrive(nodo.right)

    # n. criaturas capturadas por un héroe/dios
    # Muestra las criaturas cuyo captor coincide con el indicado.
    def listar_capturadas_por(self, heroe):
        # Auxiliar recursivo: visita los subárboles y realiza la consulta definida en esta función.
        # Parámetro root: raíz del árbol o subárbol que se está procesando.
        def recorrer(root):
            # Procesa sólo nodos existentes; None representa un subárbol vacío.
            # Continúa sólo si root contiene un dato o nodo existente.
            if root is not None:
                recorrer(root.left)
                # Ejecuta esta rama cuando se cumple: root.other_values['capturada'] == heroe.
                if root.other_values['capturada'] == heroe:
                    print(root.other_values['nombre'])
                recorrer(root.right)
        recorrer(self.root)


# (criatura, derrotado por)  ->  None = '-' en la tabla
# Guarda en CRIATURAS una lista con los datos iniciales de este bloque.
CRIATURAS = [
    ('Ceto', None), ('Tifón', 'Zeus'), ('Equidna', 'Argos Panoptes'), ('Dino', None),
    ('Pefredo', None), ('Enio', None), ('Escila', None), ('Caribdis', None),
    ('Euríale', None), ('Esteno', None), ('Medusa', 'Perseo'), ('Ladón', 'Heracles'),
    ('Águila del Cáucaso', None), ('Quimera', 'Belerofonte'), ('Hidra de Lerna', 'Heracles'),
    ('León de Nemea', 'Heracles'), ('Esfinge', 'Edipo'), ('Dragón de la Cólquida', None),
    ('Cerbero', None), ('Cerda de Cromión', 'Teseo'), ('Ortro', 'Heracles'),
    ('Toro de Creta', 'Teseo'), ('Jabalí de Calidón', 'Atalanta'), ('Carcinos', None),
    ('Gerión', 'Heracles'), ('Cloto', None), ('Láquesis', None), ('Átropos', None),
    ('Minotauro de Creta', 'Teseo'), ('Harpías', None), ('Argos Panoptes', 'Hermes'),
    ('Aves del Estínfalo', None), ('Talos', 'Medea'), ('Sirenas', None), ('Pitón', 'Apolo'),
    ('Cierva de Cerinea', None), ('Basilisco', None), ('Jabalí de Erimanto', None),
]

# Datos de entrada: registros que se cargarán o consultarán en el ejercicio.
# Guarda en DESCRIPCIONES un diccionario con los campos de este registro.
DESCRIPCIONES = {
    'Ceto': 'Diosa marina, madre de monstruos del mar',
    'Tifón': 'Monstruo gigantesco que desafió a los dioses del Olimpo',
    'Equidna': 'Mitad mujer, mitad serpiente, madre de monstruos',
    'Dino': 'Una de las Greas, hermana de Pefredo y Enio',
    'Pefredo': 'Una de las Greas, comparte un ojo y un diente con sus hermanas',
    'Enio': 'Una de las Greas, ancianas desde su nacimiento',
    'Escila': 'Monstruo marino de seis cabezas que acechaba un estrecho',
    'Caribdis': 'Remolino monstruoso que tragaba barcos enteros',
    'Euríale': 'Una de las tres Gorgonas, hermana inmortal de Medusa',
    'Esteno': 'Una de las tres Gorgonas, hermana inmortal de Medusa',
    'Medusa': 'Gorgona de cabello de serpientes que petrificaba con la mirada',
    'Ladón': 'Dragón que custodiaba las manzanas doradas del jardín de las Hespérides',
    'Águila del Cáucaso': 'Águila que devoraba cada día el hígado de Prometeo',
    'Quimera': 'Monstruo con cabeza de león, cuerpo de cabra y cola de serpiente',
    'Hidra de Lerna': 'Serpiente acuática de múltiples cabezas que se regeneraban',
    'León de Nemea': 'León de piel invulnerable que aterrorizaba Nemea',
    'Esfinge': 'Monstruo alado que planteaba un enigma a los viajeros de Tebas',
    'Dragón de la Cólquida': 'Dragón que vigilaba el Vellocino de Oro',
    'Cerbero': 'Perro de tres cabezas guardián de la entrada al Hades',
    'Cerda de Cromión': 'Gigantesca cerda que devastaba los campos de Cromión',
    'Ortro': 'Perro de dos cabezas que cuidaba el ganado de Gerión',
    'Toro de Creta': 'Toro enloquecido que asolaba la isla de Creta',
    'Jabalí de Calidón': 'Jabalí enviado por Artemisa para castigar a Calidón',
    'Carcinos': 'Cangrejo gigante que ayudó a la Hidra contra Heracles',
    'Gerión': 'Gigante de tres cuerpos dueño de un rebaño de bueyes rojos',
    'Cloto': 'Una de las Moiras, hila el hilo de la vida',
    'Láquesis': 'Una de las Moiras, mide el hilo de la vida',
    'Átropos': 'Una de las Moiras, corta el hilo de la vida',
    'Minotauro de Creta': 'Criatura con cuerpo de hombre y cabeza de toro, encerrada en el laberinto',
    'Harpías': 'Criaturas aladas con rostro de mujer que robaban comida',
    'Argos Panoptes': 'Gigante de cien ojos, guardián incansable',
    'Aves del Estínfalo': 'Aves de picos y garras de bronce que se alimentaban de hombres',
    'Talos': 'Gigante de bronce que protegía la isla de Creta',
    'Sirenas': 'Seres que atraían a los marinos con su canto hacia la muerte',
    'Pitón': 'Serpiente gigante que custodiaba el oráculo de Delfos',
    'Cierva de Cerinea': 'Cierva de cuernos dorados consagrada a Artemisa',
    'Basilisco': 'Serpiente cuya mirada y aliento podían matar',
    'Jabalí de Erimanto': 'Enorme jabalí que habitaba el monte Erimanto',
}


# Programa principal: estas instrucciones se ejecutan al abrir este archivo como programa.
# Ejecuta la demostración sólo cuando este archivo se abre como programa principal.
if __name__ == '__main__':
    # Guarda en arbol el resultado de ArbolCriaturas con los argumentos indicados.
    arbol = ArbolCriaturas()
    # Recorre CRIATURAS; en cada vuelta guarda el elemento en (nombre, vencedor).
    # Recorre CRIATURAS; en cada vuelta (nombre, vencedor) recibe el elemento correspondiente.
    for nombre, vencedor in CRIATURAS:
        arbol.cargar(nombre, vencedor)

    print('--- a. Criaturas (inorden) y quién las derrotó ---')
    arbol.listar_inorden()

    # Recorre DESCRIPCIONES.items(); en cada vuelta guarda el elemento en (nombre, texto).
    # Recorre DESCRIPCIONES.items(); en cada vuelta (nombre, texto) recibe el elemento correspondiente.
    for nombre, texto in DESCRIPCIONES.items():      # b.
        arbol.cargar_descripcion(nombre, texto)

    print('\n--- c. Información de Talos ---')
    arbol.mostrar_info('Talos')

    print('\n--- d. Los 3 que derrotaron más criaturas ---')
    # Guarda en ranking el resultado de arbol.ranking_vencedores con los argumentos indicados.
    ranking = arbol.ranking_vencedores()
    # Recorre ranking[:3]; en cada vuelta guarda el elemento en (heroe, cantidad).
    # Recorre ranking[:3]; en cada vuelta (heroe, cantidad) recibe el elemento correspondiente.
    for heroe, cantidad in ranking[:3]:
        print(f'{heroe}: {cantidad}')
    # Ejecuta esta rama cuando se cumple: ranking[3][1] == ranking[2][1].
    if ranking[3][1] == ranking[2][1]:
        print(f'(el 3.er puesto está empatado: hay más héroes/dioses con {ranking[2][1]} criatura derrotada)')

    print('\n--- e. Derrotadas por Heracles ---')
    arbol.listar_derrotadas_por('Heracles')

    print('\n--- f. Criaturas no derrotadas ---')
    arbol.listar_no_derrotadas()

    print('\n--- h. Heracles captura a Cerbero, Toro de Creta, Cierva de Cerinea y Jabalí de Erimanto ---')
    # Recorre ['Cerbero', 'Toro de Creta', 'Cierva de Cerinea', 'Jabalí de Erimanto']; en cada vuelta guarda el elemento en nombre.
    # Recorre ['Cerbero', 'Toro de Creta', 'Cierva de Cerinea', 'Jabalí de Erimanto']; en cada vuelta
    # nombre recibe el elemento correspondiente.
    for nombre in ['Cerbero', 'Toro de Creta', 'Cierva de Cerinea', 'Jabalí de Erimanto']:
        arbol.capturar(nombre, 'Heracles')
    arbol.mostrar_info('Cerbero')

    print('\n--- i. Búsqueda por coincidencia: "dra" ---')
    arbol.buscar_por_coincidencia('dra')
    print('(sin tildes)')
    arbol.buscar_por_coincidencia('aguila')

    print('\n--- j. Eliminar Basilisco y Sirenas ---')
    print('Basilisco eliminado:', arbol.eliminar('Basilisco'))
    print('Sirenas eliminadas:', arbol.eliminar('Sirenas'))

    print('\n--- k. Heracles derrotó a las Aves del Estínfalo ---')
    arbol.registrar_derrota('Aves del Estínfalo', 'Heracles')
    arbol.mostrar_info('Aves del Estínfalo')

    print('\n--- l. Ladón pasa a llamarse Dragón Ladón ---')
    arbol.renombrar('Ladón', 'Dragón Ladón')
    arbol.mostrar_info('Dragón Ladón')

    print('\n--- m. Listado por nivel ---')
    arbol.listar_por_nivel()

    print('\n--- n. Criaturas capturadas por Heracles ---')
    arbol.listar_capturadas_por('Heracles')
