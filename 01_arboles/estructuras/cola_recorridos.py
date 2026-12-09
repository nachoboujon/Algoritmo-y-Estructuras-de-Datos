# ESTRUCTURA AUXILIAR
# Cola: una fila de espera
#
# PARA QUÉ SIRVE
# Guarda datos para atenderlos en el mismo orden en que llegaron. Ejemplo: entran Ana y Luis; sale
# primero Ana. En árboles y grafos permite visitar primero los puntos más cercanos al inicio.
#
# CÓMO LEERLA
# arrive agrega al final; attention retira del principio. Esta clase no decide prioridades:
# respeta el orden de llegada.
#

class Queue():
    # Crea una fila vacía. self.__elements es la lista donde se guardarán los datos mientras
    # esperan.
    def __init__(self):
        self.__elements = []
    # Recibe un dato y lo pone al final de la fila. Los datos que ya estaban siguen delante de él.
    def arrive(self, value):
        self.__elements.append(value)
    # Retira y devuelve el primero de la fila. Por ejemplo, si entraron Ana y Luis, sale Ana. Con la
    # fila vacía devuelve None.
    def attention(self):
        return self.__elements.pop(0) if self.__elements else None
    # Devuelve cuántos datos siguen esperando en la fila.
    def size(self):
        return len(self.__elements)
    # Muestra todos los datos que esperan, sin retirarlos.
    def show(self):
        print(self.__elements)
