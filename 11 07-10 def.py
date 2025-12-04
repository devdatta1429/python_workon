def greet():
    print("hello world")
g=greet()


def greeting(name):
    print(f'hello{name}')

gt=greeting('yash')

def add():
    a= int(input("enter the value"))
    b= int(input("enter the value"))
    return a+b

a=add()

def mul(a, b, c):
    return a*b*c

m=mul(1, 2, 3)

print(g , gt, a, m)
