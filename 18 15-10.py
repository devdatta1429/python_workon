## implement a decoretor which should add customiise log message along with the result
meassages = " hello i am decoretor and i will add extra functionality to you"

def log(func):
    def dealy(func):
        def wrapper(*args,**kwargs):
            print(meassages)
            return func(*args,**kwargs)
        return wrapper
    return delay

@log('hello with ')
def greet():
    return "hello world"
        
@log
def greeting():
    return f'hello ${name}'

@log
def add(a, b):
    return a+b
