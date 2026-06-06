stk = []

stk.extend([1,2,3,4])

def push(num: int):
    stk.append(num)

def pop():
    stk.pop()

def isempty():
    if len(stk) == 0:
        print(True)
    else:
        print(False)

def peek():
    print(stk[-1])


push(5)
print(stk)

pop()
print(stk)

isempty()

peek()
