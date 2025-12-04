## implement a decoretor which should add customiise log message along with the result
#meassages = " hello i am decoretor and i will add extra functionality to you"

def _log(messages):
    def delay(func):
        def wrapper(*args,**kwargs):
            #sleep(sec)
            print(messages)
            return func(*args,**kwargs)
        return wrapper
    return delay

@_log('hello with ')
def greet():
    return "hello world"
        
@_log
def greeting():
    return f'hello ${name}'

@_log
def add(a, b):
    return a+b
