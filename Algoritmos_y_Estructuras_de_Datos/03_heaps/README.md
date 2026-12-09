# Heaps y colas de prioridad

Los archivos de estructuras conservan sus nombres para mantener los imports locales. Ejecutá los ejercicios como archivos de Python.

## [heap.py](heap.py)

Implementaciones generales de heap máximo y mínimo.

Representa un árbol completo en una lista; permite insertar, extraer, ordenar y cambiar prioridades. La versión de grafos conserva el mismo algoritmo.

Origen: `codigo/heap/heap.py`.

## [HeapMax.py](HeapMax.py)

Heap máximo especializado en pedidos.

Define Pedido y una cola de prioridad que compara solo el campo de prioridad; evita comparar objetos Pedido cuando hay empates.

Origen: `codigo/heap/HeapMax.py`.

## [ejercicio_05_prioridad_pedidos.py](ejercicio_05_prioridad_pedidos.py)

Atención de pedidos según prioridad.

Asigna prioridades 3, 2 y 1 según general, planeta o descripción; atiende primero la mayor y registra los pedidos en una bitácora.

Origen: `codigo/heap/heap_5.py`.

