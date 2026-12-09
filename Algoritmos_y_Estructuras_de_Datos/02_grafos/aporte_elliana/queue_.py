# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/queue_.py
# Guía, comparación y reparaciones: ver README.md de esta carpeta y ../../00_documentacion/APORTE_ELLIANA.md.
# EXPLICACIÓN EN ESPAÑOL
# Implementa una cola FIFO: sale primero el elemento que llegó primero.
# Origen: queue_.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Cola FIFO almacenada en una lista privada; se agrega al final y se retira del principio.
class Queue():
    # Inicializa los atributos que usará cada nueva instancia de Queue.
    def __init__(self):
        # Inicializa self.__elements como lista vacía para acumular elementos.
        # Crea el almacenamiento interno; la estructura comienza sin elementos.
        self.__elements = []
    # Agrega un dato a la estructura; en el heap lo guarda junto con su prioridad.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def arrive(self, value):
        # Agrega value al final de self.__elements.
        self.__elements.append(value)
    # Retira el siguiente dato según el orden de la estructura; devuelve None si está vacía.
    def attention(self):
        # Entrega a quien llamó la función una de dos alternativas, según se cumpla self.__elements.
        return self.__elements.pop(0) if self.__elements else None
    # Devuelve la cantidad de elementos almacenados.
    def size(self):
        # Entrega a quien llamó la función la cantidad de elementos de self.__elements.
        return len(self.__elements)
    # Muestra el contenido de la cola.
    def show(self):
        print(self.__elements)
