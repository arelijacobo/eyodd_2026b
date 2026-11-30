
# importando clase Node

from s02t0201_linked_list import Node


class SinglyLinkedList:
    # constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # metodo de insercion
    def append(self, data):
        new_node = Node(data)

        #"si hay un Tail, em nuevo nodo"
        #para 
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
#[A-->B-->C]
#[0 1 2]
#size= 3
def append_at_location(self, data, index):
    if index < 1 or index > self.size + 1:
        raise IndexError(f"Indice {index} fuera de rango")

    # Crear un nuevo nodo
    new_node = Node(data)

    # Insertar al inicio
    if index == 1:
        new_node.next = self.head
        self.head = new_node
        if self.tail == None:
            self.tail = new_node
            # Incremento en 1 el tamaño
            self.size += 1

    # Creando variables de control
    # para las inserciones inmediatas 
    current = self.head
    prev = None
    position = 1

    # Traversal (Recorrido)
    while current is not None and position < index:
        prev = current 
        current = current.next
        position += 1
    
    # LLegando a la posicion 
    # Estoy al final ?
    if current is None:
        prev.next = new_node
        self.tail = new_node
        self.size += 1
        return
    
    # Si llega a una posicion intermedia
    new_node.next = current
    prev.next = new_node
    self.size += 1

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
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker´s yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    # Imprimiendo lista
    my_list.print_list()

    print("\n--- insertando dato intermedio---")

    my_list.append_at_location("salt", 2)

    my_list.print_list()

# evaluo el valor de __name__
if __name__ == "__main__":
    main()