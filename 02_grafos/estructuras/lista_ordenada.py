# ESTRUCTURA AUXILIAR
# Lista con distintas formas de ordenar y buscar
#
# PARA QUÉ SIRVE
# Agrega consultas a una lista normal de Python. Un criterio explica qué dato comparar: por
# ejemplo, el nombre de un equipo en lugar del objeto completo.
#
# CÓMO LEERLA
# search primero ordena y luego reduce a la mitad la zona donde busca. Devuelve una posición (0
# también es válida) o None si no encuentra. El orden original de la lista puede cambiar.
#
# Los criterios están en un diccionario compartido por las instancias de esta clase.
#

from typing import Any, Optional

class List(list):

    __CRITERION_FUNCTION = {}

    # Recibe un nombre de criterio y una función que obtiene el dato a comparar. Por ejemplo, el
    # criterio value compara nombres de puntos del grafo.
    def add_criterion(self, criterion_key: str, criterion_function) -> None:
        self.__CRITERION_FUNCTION[criterion_key] = criterion_function

    # Muestra cada registro de la lista en el orden en que está guardado en ese momento.
    def show(self) -> None:
        for element in self:
            print(element)

    # Recibe el valor buscado y el criterio. Primero ordena la lista y luego divide la búsqueda por
    # mitades. Devuelve la posición encontrada o None si no existe.
    def search(self, search_value: Any, criterion: str = None) -> Optional[int]:
        self.sort_by_criterion(key_criterion=criterion)
        search_criterion = self.__CRITERION_FUNCTION.get(criterion)

        start = 0
        end = len(self) -1
        middle = (start + end) // 2

        # Sólo queda buscar entre start y end. Si el del medio es menor que lo pedido, se descarta
        # la mitad izquierda; si es mayor, la mitad derecha.
        while start <= end:

            if search_criterion is None and not isinstance(self[0], (bool, int, float, str)):
                print('no se pudo determinar criterio de busqueda')
                return None

            value = search_criterion(self[middle]) if search_criterion else self[middle]

            if value == search_value:
                return middle
            elif value < search_value:
                start = middle + 1
            else:
                end = middle -1

            middle = (start + end) // 2

    # Busca el valor con el criterio indicado y lo retira. Devuelve el registro que quitó o None si
    # no encontró coincidencia.
    def delete_value(self, value, criterion=None) -> Optional[Any]:
        index = self.search(value, criterion)

        return self.pop(index) if index is not None else None

    # Ordena la propia lista por el criterio elegido. Las posiciones de los registros pueden cambiar
    # después de esta llamada.
    def sort_by_criterion(self, key_criterion=None) -> None:

        sort_criterion = self.__CRITERION_FUNCTION.get(key_criterion)

        if sort_criterion:
            self.sort(key=sort_criterion)
        elif self and isinstance(self[0], (bool, int, float, str)):
            self.sort()
        else:
            print('no se puede ordenar la lista no se como se debe ordenar')

    # Devuelve la cantidad de registros de la lista.
    def size(self) -> int:
        return len(self)

    # Muestra personajes cuya biografía contiene alguna palabra pedida. Compara la biografía en
    # minúsculas; no devuelve una lista de resultados.
    def filter_contain_on_bio(self, values):
        for element in self:
            if any(value in element.bio.lower() for value in values):
                print(element)

    # Muestra personajes cuyo nombre empieza con alguno de los prefijos recibidos.
    def filter_start_with(self, values):
        for element in self:
            if element.name.startswith(values):
                print(element)
