##
##
##def EVENS(numbers,evens=[],i=0):
##    if i>=len(numbers):
##        return evens
##    if numbers[i]%2 ==0:
##        evens.append(numbers[i])
##    i=i+1
##    return EVENS (numbers,evens,i)
##print(EVENS([1,2,4,3,5,6,3,10,12,8]))

####################################################

##def EVENS(numbers,evens=set(),i=0):
##    if i>=len(numbers):
##        return evens
##    if type(numbers[i])==str:
##        evens.add(numbers[i])
##    i=i+1
##    return EVENS (numbers,evens,i)
##print(EVENS(('apple','google',1,3,'hi')))

####################################################
#--------------------decoretoers---------------––––

meassages = " hello i am decoretor and i will add extra functionality to you"

def log(func):
    def wrapper(*args,**kwargs):
        print(meassages)
        return func(*args,**kwargs)
    return wrapper

@log
def greet():
    return "hello world"
        
@log
def greeting():
    return f'hello ${name}'

@log
def add(a, b):
    return a+b
