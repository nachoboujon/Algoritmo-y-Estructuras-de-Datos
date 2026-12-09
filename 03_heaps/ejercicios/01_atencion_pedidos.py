# -*- coding: utf-8 -*-
# ALGORITMOS Y ESTRUCTURAS DE DATOS
# Atención de pedidos según prioridad.
# Origen: codigo/heap/heap_5.py
#
# Objetivo: Asigna prioridades 3, 2 y 1 según general, planeta o descripción; atiende primero la
# mayor y registra los pedidos en una bitácora.
#
# Edición de estudio: se agregan explicaciones sin modificar las instrucciones ejecutables.
# Las notas ERROR PREVIO / OBSERVACIÓN describen limitaciones del material original.

# Localiza las estructuras del tema para ejecutar este archivo desde cualquier carpeta.
from pathlib import Path as _RutaProyecto
import sys as _sistema
_carpeta_tema = _RutaProyecto(__file__).resolve().parents[1]
_sistema.path.insert(0, str(_carpeta_tema / "estructuras"))

from heap_pedidos import HeapMax, Pedido

# Inicialización de la cola de prioridad y la bitácora
cola_prioridad = HeapMax() 
bitacora = []  

# Agregar algunos pedidos
pedidos = [
    Pedido("Gran Inquisidor", "Lothal", "Necesito ayuda con Hera Syndulla."),
    Pedido("Agente Kallus", "Imperial", "Requiere apoyo para el Destructor Estelar."),
    Pedido("General Veers", "Hoth", "Solicito refuerzos para la batalla."),
    Pedido("General Tarkin", "Alderaan", "Necesito información sobre los rebeldes.")
]

# Determinar la prioridad y agregar a la cola
for pedido in pedidos:
    # Las reglas se evalúan de arriba hacia abajo: la primera coincidencia determina la prioridad
    # del pedido.
    if (pedido.general == "Gran Inquisidor" or
        pedido.planeta == "Lothal" or
        "Hera Syndulla" in pedido.descripcion):
        prioridad = 3  # Alta prioridad
    elif (pedido.general == "Agente Kallus" or
          "Destructor Estelar" in pedido.descripcion or
          "AT-AT" in pedido.descripcion):
        prioridad = 2  # Media prioridad
    else:
        prioridad = 1  # Baja prioridad

    # Se almacena (prioridad, Pedido). Un valor de prioridad más alto se atiende primero.
    cola_prioridad.arrive(pedido, prioridad)

# Atender los pedidos
print("Atendiendo pedidos:")
for _ in range(len(pedidos)):
    # La extracción devuelve la prioridad en [0] y el objeto Pedido en [1]. Los empates no
    # garantizan orden de llegada.
    pedido_atendido = cola_prioridad.atention()
    if pedido_atendido:
        bitacora.append(pedido_atendido[1])  # Almacenar solo el pedido en la bitácora
        print(f"Pedido atendido: {pedido_atendido[1]}")
    else:
        print("No hay más pedidos para atender.")

# Mostrar la bitácora
print("Bitácora de pedidos atendidos:")
for pedido in bitacora:
    print(pedido)
