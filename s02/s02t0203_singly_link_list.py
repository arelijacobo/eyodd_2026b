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
    # [A-->B-->C]
    # [1  2  3]
    # size = 3
    def append_at_location(self, data, index):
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

            # incremento en 1 al tamaño
            self.size += 1
            return

        # creando variable de control
        # para las inserciones intermedias
        current = self.head
        prev = None
        position = 1

        # traversal (recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # llega a la posicion
        # estoy al final?
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # si llegamos a una posicion intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    # imprimir lista
    def print_list(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next


# 1 creo una funcion principal
def main():

    # creando instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # agregando elementos a la lista
    my_list.append("strong bread flour")
    my_list.append("fresh baker's yeast")
    my_list.append("sugar")
    my_list.append("eggs")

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
            print(f"✔️  se encuentra en la lista: {found_value}")
        else:
            print(f"✖️  elemento no encontrado: {data}")


# evaluo el valor de __name__
if __name__ == "__main__":
    main()