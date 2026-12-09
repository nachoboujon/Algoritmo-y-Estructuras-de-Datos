# EJERCICIO
# Atender primero los pedidos más urgentes
#
# PARA QUÉ SIRVE
# Asignar una urgencia a cada pedido y atender antes los que tengan mayor prioridad.
#
# DATOS QUE USA
# Cada Pedido guarda general, planeta y descripción. Las reglas asignan prioridad 3 (alta), 2
# (media) o 1 (baja).
#
# IDEA PARA ENTENDERLO
# Un heap máximo mantiene arriba el pedido de mayor prioridad para poder retirarlo primero. No
# ordena toda la lista por completo.
#
# QUÉ VAS A VER
# Se imprime el orden de atención y una bitácora, que es la lista de pedidos ya atendidos.
#
# EJEMPLO PARA SEGUIRLO
# Si dos pedidos tienen la misma prioridad, este código no asegura que salga primero el que llegó
# antes.
#

# PREPARACIÓN. Estas líneas permiten encontrar las clases auxiliares de este tema. No resuelven el
# ejercicio; el trabajo con los datos empieza después de los imports.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from heap_pedidos import HeapMax, Pedido

# PASO 1. Preparamos la cola de urgencias. bitacora guardará los pedidos una vez atendidos.
cola_prioridad = HeapMax()
bitacora = []

# Cada pedido es una ficha con solicitante, planeta y descripción. Las reglas de abajo leen esos
# tres campos.
pedidos = [
    Pedido("Gran Inquisidor", "Lothal", "Necesito ayuda con Hera Syndulla."),
    Pedido("Agente Kallus", "Imperial", "Requiere apoyo para el Destructor Estelar."),
    Pedido("General Veers", "Hoth", "Solicito refuerzos para la batalla."),
    Pedido("General Tarkin", "Alderaan", "Necesito información sobre los rebeldes.")
]

# PASO 2. Calculamos la urgencia de cada pedido. Las reglas se prueban en orden: la primera que
# coincide decide la prioridad.
for pedido in pedidos:
    if (pedido.general == "Gran Inquisidor" or
        pedido.planeta == "Lothal" or
        "Hera Syndulla" in pedido.descripcion):
        # Se cumple alguna condición urgente: este pedido debe salir antes que los de prioridad 2 o
        # 1.
        prioridad = 3
    elif (pedido.general == "Agente Kallus" or
          "Destructor Estelar" in pedido.descripcion or
          "AT-AT" in pedido.descripcion):
        # No entró en la regla urgente, pero sí en la intermedia. Los demás pedidos quedarán con
        # prioridad 1.
        prioridad = 2
    else:
        prioridad = 1

    # Guardamos juntos la urgencia y la ficha. El heap conserva arriba una de las fichas con
    # prioridad más alta.
    cola_prioridad.arrive(pedido, prioridad)

print("Atendiendo pedidos:")
for _ in range(len(pedidos)):
    # PASO 3. Cada extracción devuelve (prioridad, pedido). Por eso usamos [1] para acceder a la
    # ficha y no al número de urgencia.
    pedido_atendido = cola_prioridad.atention()
    if pedido_atendido:
        # Registramos el pedido ya atendido. La bitácora permite mostrar después el orden real en
        # que salieron.
        bitacora.append(pedido_atendido[1])
        print(f"Pedido atendido: {pedido_atendido[1]}")
    else:
        print("No hay más pedidos para atender.")

print("Bitácora de pedidos atendidos:")
for pedido in bitacora:
    print(pedido)
