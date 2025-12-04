###Q1) reverse the string
##def revstring(string):
##    return string[::-1]


###---------------------------------------------------
###Q2) prime number
##def isprime(num):
##def isprime(num):
##    if num <= 1:
##        return False
##    for i in range(2, num):
##        if num % i == 0:
##            return False
##    return True



###---------------------------------------------------
###Q3) factorial
##def fact(num):
##    if num==0:
##        return 1
##    else:
##        return num * fact(num-1)

 
###---------------------------------------------------
###Q4) check pallindrome
##def palli(string):
##    if str(string)==str(string)[::-1]:
##        return True
##    return False
    
##def palli(string):
##    return str(string)==str(string)[::-1]


###---------------------------------------------------
###Q5) sorted array
##def sort1(arr):
##    return sorted(arr)[-3:]


###---------------------------------------------------
###Q6)fibonaaci
##def isfib(num):
##    a,b=0,1
##    while b< num:
##        a,b=b,a+b
##    return num==0 or num==b

###---------------------------------------------------
###Q.8) vowels in string
##def isvowels(string):
##    count=0
##    for i in string.lower():
##        if i in ('a','e','i','o','u'):
##            count+=1
##    return count

###---------------------------------------------------
###Q9) sum of digits
##def sum_num(numbers):
##    count=0
##    for i in str(numbers):
##         count+=int(i)
##    return count
##

##def num(sentence):
##    count=0
##    for char in str(sentence):
##        count+=int(char)
##    return count


###---------------------------------------------------
###
##def revstring(string):
##    return string[::-1]


###---------------------------------------------------
###
##def isprime(num):
##    if num < 2:
##        return False
##    for i in range(2,num):
##        if num % i==0:
##            return False
##    return True

###---------------------------------------------------
###
##def facto(num):
##    if num==0:
##        return 1
##    else:
##        return num * facto(num-1)

###---------------------------------------------------
###
##def palli(string):
##    return str(string)==str(string)[::-1]


###---------------------------------------------------
###bb
def fibo(num):
    a,b=0,1
    while b < num :
        a,b=b,a+b
    return num==0 or num==b
