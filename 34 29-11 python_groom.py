##def is pali(data):
##    return data==data[::-1]
##
##rev=''
##for ch in data:
##    rev=ch+rev
##return data==rev

#--------------------------------------------------------------------------

####write ap to get duplicate svalues from the list
##lst=[1,2,3,4,5,4,6,8,8,9]
##
##print([i for i in set(lst) if lst.count(i)>1])
##
##
###--------------------------------------------------------------------------
###WAPT get a sencond largest given word in sentence
##
##ab = 'she sells sea shells on sea shore'
##
### split the sentence into words
##xyz = ab.split()
##xyz.sort(key=len)
##print(xyz[-2])
##

#--------------------------------------------------------------------------
#the givrn number is prime number or not
##num=6
##count=0
##for i in range(1,num+1):
##    if num%i==0:
##        count+=1
##if count!=2:
##    print('not a prime')
##else:
##    print('prime')


##def is_prime(num):
##    if num < 2:
##        return False
##
##    for i in range(2, num):
##        if num % i == 0:
##            return False
##
##    return True
##
##data = 6
##print(is_prime(data))
#--------------------------------------------------------------------------
#write a program to perfect number

##for i in range(1,num):
##    if num%i==0:
##        sum+=i
##if sum==num:
##    print('its a perfect number')
##else:
##    print('its a not perfect number')

#--------------------------------------------------------------------------
##waprt its a armstrong number
##number=136
##digits=1 ,2
##
##for i in str(number):
##    print(int(i)**len(number))


##def isarmstrong(num):
##    st_num=str(num)
##    sum=0
##    for digit in st_num:
##        sum+= int(digit)**len(st_num)
##    return sum ==num
##isarmstrong(153)

#--------------------------------------------------------------------------
##waprt to check is fibonacci num
##
##def isfib(num):
##    a,b=0,1
##    while b< num:
##        a,b=b,a+b
##    return num==0 or num==b

#--------------------------------------------------------------------------
##given program is leap year or not

def leap(num):
    if (num%4==0 and num%100!=0)or num%400==0:
        return True
    return False
