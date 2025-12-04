#############################################################################
### 1. WAPT find relation between user entered to integer numbers

##a = int(input('enter 1st number'))
##b = int(input('enter 2nd number'))
##if a>b:
##    print("input 1st is bigger")
##elif b>a:
##    print("input 2nd is bigger")
##elif a==b:
##    print("input 1st is equal to 2nd")


#############################################################################
### 2. WAPT check whether chara6ter is lowercase or uppercase or digit or spec. charcter

##data= (input("enter the data"))
##if data.isupper():
##    print("it is upper")
##elif data.islower():
##    print("it is lower")
##elif data.isdigit():
##    print("it is digit")
##else :
##    print("it is special char")


#############################################################################
### 4. WAPT predict result of students based on percentage

a= float(input("enter obtain marks"))
b= float(input("enter out of marks"))
c = ((a*100)/b)
print(c)
if c < 35.0:
    print('you failed')
elif 35.0 <= c <= 50.9:
    print('just pass')
elif 51.0 <= c <= 60.9:
    print('2nd grade')
elif 61.0 <= c <= 80.9:
    print('1st grade')
elif 81.0 <= c <= 100:
    print('excellent')
