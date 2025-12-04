## wapt print numbers 1 to 10 without using the looping statements

##def countdown(i=1):
##    if i<=10:
##        print(i)
##        i=i+1
##        countdown(i)
##countdown()


##def stri(name,i=0):
##    if i<len(name):
##        print(name[i])
##        i+=1
##        stri(name,i)
##
##stri('YASH')

####wapt to get sum of the natural number
def sumk(n,sum=0,i=1):
    if i<= n:
        sum=sum+i
        i+=1
        return sumk(n,sum,i)
    else:
        return sum
print(sumk(5))

####wapt to find factorial number of any number using recurssion
def sumk(n,sum=1,i=1):
    if i<= n:
        sum=sum*i
        i+=1
        return sumk(n,sum,i)
    else:
        return sum
print(sumk(5))
