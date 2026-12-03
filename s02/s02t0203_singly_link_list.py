# importando clase Node
from s02t0201_linked_list import Node


class SinglyLinkedList:
    # constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # busqueda de datos en la lista
    def search(self, data):
        current = self.head

        while current is not None:
            if current.data.lower() == data.lower():
                return current.data

            current = current.next

        return None

    # metodo de insercion
    def append(self, data):
        new_node = Node(data)

        # si hay un Tail, el nuevo nodo se agrega al final
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node

        # si no hay tail
        else:
            self.tail = new_node
            self.head = new_node

        # se incrementa size en 1
        self.size += 1

    # insertando en posicion intermedia
    def append_at_location(self, data, index):

        # validar indice
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        # crear un nuevo nodo
        new_node = Node(data)

        # insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            self.size += 1
            return

        # creando variable de control
        current = self.head
        prev = None
        position = 1

        # recorrido
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # insertar al final
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # insertar en posicion intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    # borrando el primer elemento de la lista
    def delete_first(self):

        # esta lista vacia?
        if self.head is None:
            print("lista vacia, no se puede eliminar nodo")
            return None

        deleted_data = self.head.data
        self.head = self.head.next

        # quedo la lista vacia ahora?
        if self.head is None:
            self.tail = None

        # actualizo size
        self.size -= 1

        return deleted_data

    # borrando el ultimo elemento de la lista
    def delete_last(self):

        # si la lista esta vacia
        if self.tail is None:
            print("lista vacia, no se puede eliminar ultimo nodo")
            return None

        # si la lista tiene solo un elemento
        if self.head.next is None:
            deleted_data = self.tail.data
            self.head = None
            self.tail = None
            self.size -= 1
            return deleted_data

        # cuando la lista tiene mas de un nodo
        current = self.head

        while current.next.next:
            current = current.next

        deleted_data = current.next.data
        current.next = None
        self.tail = current
        self.size -= 1

        return deleted_data

    # eliminando un nodo por su valor
    def delete_by_value(self, value):

        # caso 1: lista vacia
        if self.head is None:
            print("lista vacia, no se puede borrar nada")
            return None

        # caso 2: eliminar el primer nodo
        if self.head.data == value:
            return self.delete_first()

        # caso 3: buscar el nodo
        current = self.head

        while current.next and current.next.data != value:
            current = current.next

        # si llegamos al final
        if current.next is None:
            print(f"no se reconoce el valor {value} en la lista")
            return None

        # si se encuentra el valor
        deleted_data = current.next.data
        current.next = current.next.next

        # si el nodo eliminado era el ultimo
        if current.next is None:
            self.tail = current

        self.size -= 1

        return deleted_data

    # imprimir lista
    def print_list(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next


# funcion principal
def main():

    # creando instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # agregando elementos a la lista
    my_list.append("strong bread flour")
    my_list.append("fresh baker's yeast")
    my_list.append("sugar")
    my_list.append("eggs")

    # borrando un nodo por su valor
    del_value = my_list.delete_by_value("strong bread flour")

    if del_value is not None:
        print(f"✅ se borro exitosamente el valor {del_value}")
    else:
        print("❎ no se encontro el valor a borrar")

    # imprimir lista
    my_list.print_list()

    print("\n--- insertando dato intermedio ---")

    my_list.append_at_location("salt", 2)

    my_list.print_list()

    # probando la funcion de busqueda
    data_to_search = ["salt", "pepper", "sugar"]

    for data in data_to_search:
        found_value = my_list.search(data)

        if found_value:
            print(f"✅ se encuentra en la lista: {found_value}")
        else:
            print(f"❎ elemento no encontrado: {data}")

    # borrando el primer nodo
    print("\n--- eliminando primer nodo ---")

    deleted_data = my_list.delete_first()
    print(f"Elemento eliminado: {deleted_data}")

    my_list.print_list()

    # borrando el ultimo nodo
    print("\n--- eliminando ultimo nodo ---")

    deleted_data = my_list.delete_last()
    print(f"Elemento eliminado: {deleted_data}")

    my_list.print_list()


# evaluo el valor de __name__
if __name__ == "__main__":
    main()