#--------------------decoretoers---------------––––

##meassages = " hello i am decoretor and i will add extra functionality to you"
##
##def log(func):
##    def wrapper(*args,**kwargs):
##        result=func(*args,**kwargs)
##        if type(result)==str:
##            return result[::-1]
##         return result
##    return wrapper
##
##@log
##def greet():
##    return "hello world"
##        
##@log
##def greeting():
##    return f'hello ${name}'
##
##@log
##def add(a, b):
##    return a+b

####################################################################################
#implement a decoretor it will convert call back function
#positive only if there is negative output.

##meassages = " hello i am decoretor and i will add extra functionality to you"
##
##def log(func):
##    def wrapper(*args,**kwargs):
##        result=func(*args,**kwargs)
##        if result>0:
##            return result
##        return -result
##    return wrapper
##
##def log(func):
##    def wrapper(*args,**kwargs):
##        return abs(func(*args,**kwargs))
####################################################################################
#### abs is buildin function  that converts any negative number into postive
##    return wrapper
##@log
##def add(a, b):
##    return a+b

####################################################################################
#implemnt a decoretor is should allowed the execution call back functiion
#on for positional arguments
##def log(func):
##    def wrapper(*args,**kwargs):
##        if kwargs:
##            return 'you can pass on positional args'
##        return func(*args,**kwargs)  
##    return wrapper
##
##@log
##def greet():
##    return "hello world"
##        
##@log
##def greeting():
##    return f'hello ${name}'
##
##@log
##def add(a, b):
##    return a+b

####################################################################################
#implemnt a decoretor it should have execution time of that function along with result

from time import sleep,time
def execution_time(func):
    def wrapper(*args,**kwargs):
        start_time=time()
        result=func(*args,**kwargs)
        end_time=time()
        print(f'execution tiime{end_time-start_time}')
        return result
    return wrapper

@execution_time
def add(a, b):
    sleep(1)
    return a+b

