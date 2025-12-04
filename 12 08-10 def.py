##def check_even(n):
##    if n % 2 ==0:
##        return 'it is even number'
##    else:
##        return 'it is even number'
##
##print(check_even(2))
##
##def check_even(n):
##    if n % 2 ==0:
##        return 'it is even number'
##    return 'it is even number'
##
##print(check_even(2))


##wapt check if the number is positive or if positive return true or false

##def posti(n):
##    return n>=0
##
##print(posti(5))
##
##
#### wapt to check given char is uppercase
##def char(i):
##    return 'A' <= i <= 'Z'
##print(char('D'))


## wapt the specified char is present string or not

##def str(char,string):
##    return char in string
##
##print(str('a','abc'))


## wapt  implement a length of the collectin without using len

##def length (collection):
##    count=0
##    for value incollection:
##        count+1
##    return count
##
##print(length('applr'))
##print(length([1,2,3,4,5]))

## wapt check string is pallindrome of not

##def pallindrome(st):
##    return st==st[::-1]


## wapt to return list of even number between the user given limits
##def evennum(m,n):
##    lst=[]
##    for i in range(m,n):
##        if n%2==0:
##            lst.append(i)
##    return lst
##
##evennum(int(input("enter uot num")))



# wapt check the num is perfect number or not
##def perfectnum(m):
##    count=0
##    for i in range(1,m):
##        if m%i==0:
##            count+=i
##    if m==count:
##        print("this is perfect num")
##    else:
##        print('this is not perfect num')
##    return count

##def perfectnum(m):
##    count=0
##    for i in range(1,m):
##        if m%i==0:
##            count+=i
##    return m==count:

##print(perfectnum(6))


###wapt tp print given num is prime number or not
#def primenum(num):
##    for i in range(2,num):
##        if num%i==0:
##            return False
##    return True
##
##print(primenum(8))
##
##i=8
##while True:
##    count=0
##    if isprime(i):
##        print(i)
##        i<count
##        break
##    i+=1


# armstrong number
##def mnumber(num):
##    count=0
##    digits=str(num)
##    for digit in digits:
##        count+= int(digit)**len(digits)
##    return count
##print(mnumber(153))       


#implment the logic of calculator for 2 argument of the function based on the
#operatonal codes if the n operation code is 1 return the sum of the 2 arguments




def calci(num1,num2,num3):
    if num3==1:
        return f'{num1+num2}'
    elif num3==2:
        return f'{num1*num2}'
    elif num3==3:
        return f'{num1-num2}'
    elif num3==4:
        return f'{num1/num2}'
    return 'this is wring code'
print(calci(5,8,2))
        
# sum of min 3 num an d max 5 number

def add(n1,n2,n3,n4=0,n5=0):
    return (n1+n2+n3+n4+n5)
