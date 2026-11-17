# importando clase Node
from s02t0201_linked_list import Node


class SinglyLinkedList:
    # constructor
    def __init__(self):
        self.head = None

    # metodo de insercion
    def append(self, data):
        new_node = Node(data)

        # si la lista esta vacia
        # apuntamos el head al nuevo nodo
        # que se creo
        if not self.head:
            self.head = new_node
            return

        # si la lista no esta vacia, hay
        # que recorrer el nodo hasta el final
        # estableciendo el nodo actual
        current_node = self.head

        while current_node.next:
            current_node = current_node.next

        # que hacemos ahora
        current_node.next = new_node


# 1 creo una funcion principal
def main():

    # creando instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # agregando elementos a la lista
    my_list.append(30)
    my_list.append(59)
    my_list.append(80)
    my_list.append(100)

    # recorrer la lista
    for value in my_list.head.iter():
        print(f"{value},", end="")
    print()

# evaluo el valor de __name__
if __name__ == "__main__":
    main()
