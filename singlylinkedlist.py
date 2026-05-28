class Node:

    def __init__(self, val, next = None):

        self.val = val
        self.next = next

    def __str__(self):
        
        return str(self.val)
    
head = Node(1)
a = Node(2)
b = Node(3)
c = Node(4)

head.next = a
a.next = b
b.next = c

#print(head)

def display(head):
    curr = head
    elements = []
    while curr:
        elements.append(str(curr.val))
        curr = curr.next

    print(' -> '.join(elements))

display(head)

def insert_at_beginning(head, val, next = None):
    new_node = Node(val)
    new_node.next = head
    head = new_node
    display(head)
    return head

#head = insert_at_beginning(head, 0)

def insert_at_end(head, val, next = None):
    new_node = Node(val)
    curr = head
    while curr:
        if curr.next == None:
            curr.next = new_node
            break
        else:
            curr = curr.next
    display(head)

# insert_at_end(head, 5)

def search(head, val):
    curr = head
    count = 0
    while curr:
        if curr.val == val:
            return count
        else:
            count += 1
            curr = curr.next

position = search(head, 3)
#print(position)        

def delete_first_node(head):
     
     head = head.next
     display(head)

#head = delete_first_node(head)

def insert_at_position(head, val, position):
    new_node = Node(val)
    
    if position == 0:
        new_node.next = head
        head = new_node
        display(head)
        return head
    
    else:
        curr = head
        count = 0
        while curr and count < position - 1:
            curr = curr.next
            count += 1

        if curr == None:
            print("position out of range")
            return None
        
        new_node.next = curr.next
        curr.next = new_node

        return head

#head = insert_at_position(head, 99, 2)
#display(head)

def delete_at_particular_position(head, position):

    if position == 0:
        head = head.next
        return head
    else:
        curr = head
        temp = head
        count1 = 0
        count2 = 0

        while curr and count1 < position-1:
            curr = curr.next
            count1 += 1

        while temp and count2 < position:
            temp = temp.next
            count2 += 1

    curr.next = temp.next
    return head

head = delete_at_particular_position(head, 1)
display(head)
            








        
