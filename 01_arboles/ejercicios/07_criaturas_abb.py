# EJERCICIO
# Catálogo de criaturas con árbol de búsqueda
#
# PARA QUÉ SIRVE
# Guardar la ficha de cada criatura y consultar su descripción, quién la derrotó y quién la
# capturó.
#
# DATOS QUE USA
# Cada nombre tiene un diccionario con description, hero_defeated y captured_by. Esos campos
# significan descripción, vencedor y captor.
#
# IDEA PARA ENTENDERLO
# El árbol permite localizar una criatura por su nombre. Después se lee o modifica su ficha.
#
# QUÉ VAS A VER
# Se muestran fichas, un ranking y grupos de criaturas. Algunas consultas sólo revisan los nombres
# escritos en listas fijas, no todo el árbol.
#
# EJEMPLO PARA SEGUIRLO
# Esta versión tiene una limitación: cambiar Ladón por Dragón Ladón directamente puede dejarlo en
# un lugar incorrecto del árbol. Está señalado donde ocurre.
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

arbol = BinaryTree()

# PASO 1. Cargamos fichas. El nombre ordena el árbol; el diccionario guarda los otros datos de la
# criatura.
arbol.insert_node("Talos", other_value={"description": "Un autómata de bronce", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Cerbero", other_value={"description": "Perro de tres cabezas que guardaba el inframundo", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Toro de Creta", other_value={"description": "Un toro enorme que fue capturado por Heracles", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Cierva Cerinea", other_value={"description": "Una cierva mágica", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Jabalí de Erimanto", other_value={"description": "Un jabalí gigante", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Hidra de Lerna", other_value={"description": "Una serpiente de múltiples cabezas", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("León de Nemea", other_value={"description": "Un león invulnerable", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Quimera", other_value={"description": "Criatura con partes de león, cabra y serpiente", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Aves del Estínfalo", other_value={"description": "Aves carnívoras con plumas metálicas", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Medusa", other_value={"description": "Criatura con serpientes en la cabeza", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Ladón", other_value={"description": "Dragón que custodia las manzanas de oro", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Sirenas", other_value={"description": "Criaturas marinas con cantos hipnóticos", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Basilisco", other_value={"description": "Un monstruo con mirada mortal", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Jabalí de Calidón", other_value={"description": "Jabalí gigante que fue cazado por héroes", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})
arbol.insert_node("Cierva de Cerinea", other_value={"description": "Una cierva mágica", "hero_defeated": "Ninguno", "captured_by": "Ninguno"})

# PASO 2. Localizamos la criatura y actualizamos su ficha. Derrotar y capturar son datos diferentes.
arbol.search("Cerbero").other_value["hero_defeated"] = "Heracles"
arbol.search("Toro de Creta").other_value["hero_defeated"] = "Heracles"
arbol.search("Cierva Cerinea").other_value["hero_defeated"] = "Heracles"
arbol.search("Jabalí de Erimanto").other_value["hero_defeated"] = "Heracles"
arbol.search("Aves del Estínfalo").other_value["hero_defeated"] = "Heracles"
arbol.search("Cerbero").other_value["captured_by"] = "Heracles"
arbol.search("Toro de Creta").other_value["captured_by"] = "Heracles"
arbol.search("Cierva Cerinea").other_value["captured_by"] = "Heracles"
arbol.search("Jabalí de Erimanto").other_value["captured_by"] = "Heracles"

print("Listado inorden de criaturas y quienes las derrotaron:")
# Esta llamada muestra sólo nombres en orden alfabético. Aunque el título diga "quienes las
# derrotaron", ese dato no se imprime aquí.
arbol.inorden()

print("\nInformación de Talos:")
# Buscamos una vez a Talos y conservamos su nodo para leer todos los campos de su ficha.
talos_info = arbol.search("Talos")
print(f"Nombre: {talos_info.value}, Descripción: {talos_info.other_value['description']}, Héroe que la derrotó: {talos_info.other_value['hero_defeated']}, Capturada por: {talos_info.other_value['captured_by']}")

# PASO 3. Contamos victorias por héroe. OJO: el ciclo de abajo sólo usa sus cinco nombres escritos;
# no examina automáticamente todas las criaturas.
heroes_count = {}
for criatura in ["Cerbero", "Toro de Creta", "Cierva Cerinea", "Jabalí de Erimanto", "Aves del Estínfalo"]:
    héroe = arbol.search(criatura).other_value['hero_defeated']
    if héroe != "Ninguno":
        if héroe in heroes_count:
            heroes_count[héroe] += 1
        else:
            heroes_count[héroe] = 1

# Ordenamos por cantidad de victorias, del mayor al menor, y tomamos como máximo los tres primeros.
top_heroes = sorted(heroes_count.items(), key=lambda x: x[1], reverse=True)[:3]
print("\nTop 3 héroes que derrotaron criaturas:")
for héroe, cantidad in top_heroes:
    print(f"Héroe: {héroe}, Cantidad de criaturas derrotadas: {cantidad}")

print("\nCriaturas derrotadas por Heracles:")
for criatura in ["Cerbero", "Toro de Creta", "Cierva Cerinea", "Jabalí de Erimanto", "Aves del Estínfalo"]:
    if arbol.search(criatura).other_value['hero_defeated'] == "Heracles":
        print(criatura)

print("\nCriaturas que no han sido derrotadas:")
for criatura in ["Talos", "Hidra de Lerna", "León de Nemea", "Quimera", "Medusa", "Ladón", "Sirenas", "Basilisco"]:
    if arbol.search(criatura).other_value['hero_defeated'] == "Ninguno":
        print(criatura)

# PASO 4. Quitamos dos criaturas del catálogo. El método debe volver a conectar los nodos restantes.
arbol.delete_node("Basilisco")
arbol.delete_node("Sirenas")

arbol.search("Aves del Estínfalo").other_value['hero_defeated'] = "Heracles (derrotó a varias)"

# LIMITACIÓN: esto cambia la clave sin mover su nodo. El nombre nuevo puede quedar fuera de lugar;
# para hacerlo bien habría que quitar la ficha y reinsertarla.
arbol.search("Ladón").value = "Dragón Ladón"

print("\nListado por nivel del árbol:")
arbol.by_level()

print("\nCriaturas capturadas por Heracles:")
for criatura in ["Cerbero", "Toro de Creta", "Cierva Cerinea", "Jabalí de Erimanto"]:
    if arbol.search(criatura).other_value['captured_by'] == "Heracles":
        print(criatura)
