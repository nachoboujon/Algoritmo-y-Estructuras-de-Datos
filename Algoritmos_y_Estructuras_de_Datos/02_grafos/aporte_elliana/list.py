# Fuente: https://github.com/EllianaDuarte11/Algoritmos-2026/blob/bdd8b725f2b897c67d4d68cbaa39deae7cabe2f4/list.py
# Guía, comparación y reparaciones: ver README.md de esta carpeta y ../../00_documentacion/APORTE_ELLIANA.md.
# EXPLICACIÓN EN ESPAÑOL
# Extiende list con criterios de ordenamiento y búsqueda binaria.
# Origen: list.py
# Los comentarios explican el código; las reparaciones están detalladas en CAMBIOS.md.

# Carga Any, Optional desde typing para reutilizar sus operaciones.
from typing import Any, Optional

# Hereda de list y añade criterios, ordenamiento y búsqueda binaria.
class List(list):

    # Guarda en __CRITERION_FUNCTION un diccionario vacío para acumular claves y valores.
    __CRITERION_FUNCTION = {}

    # Registra una función que extrae la clave para un criterio de comparación.
    def add_criterion(self, criterion_key: str, criterion_function) -> None:
        # Actualiza self.__CRITERION_FUNCTION[criterion_key] con criterion_function.
        self.__CRITERION_FUNCTION[criterion_key] = criterion_function

    # Recorre los elementos e imprime cada uno.
    def show(self) -> None:
        # Recorre self; en cada vuelta guarda el elemento en element.
        # Recorre self; en cada vuelta element recibe el elemento correspondiente.
        for element in self:
            print(element)

    # Ordena por criterio y hace búsqueda binaria; devuelve un índice o None. Modifica el orden de la lista.
    # Parámetro search_value: texto inicial o clave usada como filtro de búsqueda.
    def search(self, search_value: Any, criterion: str = None) -> Optional[int]:
        self.sort_by_criterion(key_criterion=criterion)
        # Guarda en search_criterion el resultado de self.__CRITERION_FUNCTION.get con los argumentos
        # indicados.
        search_criterion = self.__CRITERION_FUNCTION.get(criterion)

        # Guarda en start 0.
        start = 0
        # Guarda en end el cálculo len(self) - 1.
        end = len(self) -1
        # Guarda en middle el cálculo (start + end) // 2.
        middle = (start + end) // 2

        # Reduce a la mitad el intervalo de búsqueda hasta encontrar la clave o agotarlo.
        # Repite el bloque mientras se cumpla start <= end.
        while start <= end:

            # Ejecuta esta rama cuando se cumple: search_criterion is None and (not isinstance(self[0],
            # (bool, int, float, str))).
            if search_criterion is None and not isinstance(self[0], (bool, int, float, str)):
                print('no se pudo determinar criterio de busqueda')
                # Entrega a quien llamó la función None, que indica ausencia de dato o de nodo.
                return None

            # Guarda en value una de dos alternativas, según se cumpla search_criterion.
            value = search_criterion(self[middle]) if search_criterion else self[middle]

            # Ejecuta esta rama cuando se cumple: value == search_value.
            if value == search_value:
                # Entrega a quien llamó la función middle.
                return middle
            # Ejecuta esta rama cuando se cumple: value < search_value.
            elif value < search_value:
                # Guarda en start el cálculo middle + 1.
                start = middle + 1
            else:
                # Guarda en end el cálculo middle - 1.
                end = middle -1

            # Guarda en middle el cálculo (start + end) // 2.
            middle = (start + end) // 2

    # insertar vamos a mantener el append o el insert puede definir un insert_value si lo desean

    # Busca por criterio y retira el elemento encontrado; devuelve None si no existe.
    # Parámetro value: valor que se almacena, busca o elimina según la operación.
    def delete_value(self, value, criterion=None) -> Optional[Any]:
        # Guarda en index el resultado de buscar en self; comprobá si existe antes de usarlo.
        index = self.search(value, criterion)

        # Entrega a quien llamó la función una de dos alternativas, según se cumpla index is not None.
        return self.pop(index) if index is not None else None

    # Ordena la propia lista con la función asociada al criterio elegido.
    def sort_by_criterion(self, key_criterion=None) -> None:

        # Guarda en sort_criterion el resultado de self.__CRITERION_FUNCTION.get con los argumentos
        # indicados.
        sort_criterion = self.__CRITERION_FUNCTION.get(key_criterion)

        # Ejecuta esta rama cuando se cumple: sort_criterion.
        if sort_criterion:
            self.sort(key=sort_criterion)
        # Ejecuta esta rama cuando se cumple: self and isinstance(self[0], (bool, int, float, str)).
        elif self and isinstance(self[0], (bool, int, float, str)):
            self.sort()
        else:
            print('no se puede ordenar la lista no se como se debe ordenar')

    # Devuelve la cantidad de elementos almacenados.
    def size(self) -> int:
        # Entrega a quien llamó la función la cantidad de elementos de self.
        return len(self)

    # Imprime registros cuya biografía en minúsculas contiene alguna de las palabras indicadas.
    def filter_contain_on_bio(self, values):
        # Recorre self; en cada vuelta guarda el elemento en element.
        # Recorre self; en cada vuelta element recibe el elemento correspondiente.
        for element in self:
            # Ejecuta esta rama cuando se cumple: any((value in element.bio.lower() for value in
            # values)).
            if any(value in element.bio.lower() for value in values):
                print(element)

    # Imprime registros cuyo nombre comienza con alguno de los prefijos indicados.
    def filter_start_with(self, values):
        # Recorre self; en cada vuelta guarda el elemento en element.
        # Recorre self; en cada vuelta element recibe el elemento correspondiente.
        for element in self:
            # Ejecuta esta rama cuando se cumple: element.name.startswith(values).
            if element.name.startswith(values):
                print(element)
