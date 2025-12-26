def create_stack():
    stack=list()
    return stack

def isempty(stack):
    return len(stack)==0

def push(stack,n):
    stack.append(n)
    print("pushed item:"+n)

def pop(stack):
    if (isempty(stack)): 
        return "stack is empty"
    else:
        return stack.pop()
def show(stack):
    print("the stack element are:")
    for i in stack:
        print(i)
stack=create_stack()
push(stack,str(10)) 
push(stack,str(20))
push(stack,str(30))
push(stack,str(40))
print("popped item: "+pop(stack))
print("popped item: "+pop(stack))
#print("popped item: "+pop(stack))
#print("popped item: "+pop(stack))
#print("popped item: "+pop(stack))
show(stack)