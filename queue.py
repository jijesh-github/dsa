from collections import deque

queue = deque()

queue.extend([1,2,3,4,5])
print(queue)


def push(num: int):
    queue.append(num)
    print(queue)

def pop():
    queue.popleft()
    print(queue)

def isempty():
    if len(queue) == 0:
        print(True)
    else:
        print(False)

def peek():
    print(queue[0])
    print(queue)


push(6)
pop()
