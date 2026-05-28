class Node:

    def __init__(self,val, prev = None, next = None):
        
        self.val = val
        self.prev = prev
        self.next = next

    def __str__(self):
        
        return str(self.val)
    
head = tail = Node(1)

def display(head):

    curr = head
    elements = []
    while curr:
        elements.append(str(curr.val))
        curr = curr.next

    print(' <-> '.join(elements))

display(head)

def insert_at_beginnning(head, val):

    new_node = Node(val)
    head.prev = new_node
    new_node.next = head
    head = new_node
    return head

head = insert_at_beginnning(head, 0)
head = insert_at_beginnning(head, 22)
head = insert_at_beginnning(head, 44)
display(head)

def insert_at_end(tail, val):
    new_node = Node(val)
    tail.next = new_node
    new_node.prev = tail
    tail = new_node
    return tail

tail = insert_at_end(tail, 4)
tail = insert_at_end(tail, 5)
tail = insert_at_end(tail, 99)
display(head)

def delete_at_beginning(head):

    head = head.next
    head.prev = None
    return head

#head = delete_at_beginning(head)
#display(head)

def delete_at_end(tail):

    tail = tail.prev
    tail.next = None
    return tail

#tail = delete_at_end(tail)
#display(head)

def number_of_nodes(head):

    curr = head
    count = 0
    while curr:
        curr = curr.next
        count += 1

    return count 

def insert_at_position(head, tail, val, position):
    new_node = Node(val)
    count1 = 0
    count2 = number_of_nodes(head)
    nodes = number_of_nodes(head)
    num = nodes/2
    if position == 0:
        new_node = Node(val)
        head.prev = new_node
        new_node.next = head
        head = new_node
        return head
    elif position < num:
        curr = head
        while curr and count1 < position -1 :
            curr = curr.next
            count1 += 1

        new_node.next = curr.next
        curr.next = new_node
        new_node.prev = curr
        return head
    
    elif position > num:
        curr = tail
        while curr and count2 - 1  > position - 1:
            curr = curr.prev
            count2 -= 1

        new_node.next = curr.next
        new_node.prev = curr
        curr.next = new_node
        return head
    
head = insert_at_position(head, tail, 55, 4)
head = insert_at_position(head, tail, 77, 3)
display(head)

def delete_at_position(head, tail, position):

    count1 = 0
    count2 = 0
    nodes = number_of_nodes(head)
    num = nodes/2

    if position == 0:

        head = head.next
        head.prev = None
        return head
          
    elif position < num:

        count1 = 0
        count2 = 0
        curr = head
        temp = head
        while curr and count1 < position - 1:
            curr = curr.next
            count1 += 1
        while temp and count2 < position + 1:
            temp = temp.next
            count2 += 1

        curr.next = temp
        temp.prev = curr
        return head

    elif position > num:

        count1 = number_of_nodes(head)
        count2 = number_of_nodes(head)
        curr = tail
        temp = tail

        while curr and count1 - 1  > position - 1:
            curr = curr.prev
            count1 -= 1

        while temp and count2 - 1 > position + 1 : 
            temp = temp.prev
            count2 -= 1

        curr.next = temp
        temp.prev = curr
        return head
    
head = delete_at_position(head, tail, 4)
display(head)
