#####################################################################
### wap to extract all uppercase vowel present inside given string

##st='YALLeShA ROcKY'
##
##vowel='AEIOU'
##lis=[]
##for i in st:
##    if i in vowel:
##        lis+=i
##    
##print(lis)


#####################################################################
###wap to find length of given collection without using len function

##user=eval(input("enter the data"))
##count=0
##for i in user:
##    count=count+1
##print(count)


#####################################################################
### wap to extract all uppercase and lowercase and digit and special
#symbols separate from given string

st='YAlleSH@19$'
count=''
upper=''
lower=''
symbol=''
for i in st:
    if i.isdigit():
        count+=i
    elif i.isupper():
        upper+=i
    elif i.islower():
        lower+=i
    else:
        symbol+=i
print(count,upper,lower,symbol)
    

#####################################################################
### wap to count specified char for given str

##st='hello'
##ch='l'
##count=0
##for i in st:
##    if ch in i:
##        count=count+1
##print(count)

#####################################################################
### wap to get sum of only integers present inside the given list

##lst=[2,'apple',3,'google',True,1,4.5]
##count=0
##for i in lst:
##    if type(i)==int:
##        count=count+i
##print(count)



######################################################################
###########################  HOME WRK QUE   #########################
##############  BEFORE BHAVESH INTERVIEW DAY    ####################
#######################################################################

#####################################################################
## 7 wapt print number from 1 to 10

##for i in range(1,10):
##    print(i)
######################################################################
# 8 wap to find  the factorial of a given no

##n=5
##f=1
##for i in range(1,n+1):
##    f=f*i
##
##print(f)

#
######################################################################
#9 wap to print the devices of given number

6=1,2,3,6
data =int(input("enter your num"))

for i in range(1,data+1):
    if data%i==0:
      print(i)

######################################################################
##10 wap to print sum of the devices of given number excluding that number

##n=6
##count=0
##for i in range(1,n):
##    if n%i==0:
##       count=count+i
##
##print(count)
##


######################################################################
# IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//
# IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//IMP//
## 10 wap to check whether given numbers is perfect number or not

##n=28
##count=0
##for i in range(1,n):
##    if n%i==0:
##        count=count+i
##if n==count:
##            print("yes it is perfect number")
##else:
##            print("no it is not")


######################################################################
## 13 wap to print multiplication table for any number
##
##table=int(input("enter the number"))
##for i in range(1,11):
##    print(f'{i}*{table}={i*table}')


######################################################################
## 14 wap to print sum of n natural number

##num=int(input("enter the number"))
##count=0
##for i in range(1,num+1):
##    count=count+i
##    print(count)


######################################################################
## 15 wap to get sum of all integer numbers present inside the list:

##lst=[1,2,3,4,'st',10]
##count=0
##for i in lst:
##    if type(i)==int:
##        count=count+i
##        print(count)


######################################################################
## 16 wap to reverse the string with out using built in function

##stri='asdfh'
##st=''
##for ch in stri:
##    st=ch+st
##print(st)

######################################################################
## 17 wapt get following output,
#input='hello'
#output={0:'h',1:'e',2:'l',3:'l',4:'o'}

##str='hello'
##st ={}
##
##for i in str:
##    st[i]= str[i]
##print(st)


######################################################################
## #18 wap to get following output ,
##input=['hai','hello','how','are','you']
##
# words=['hai','hello','how','are','you']
# word_len={}
# for word in words:
#     count=0
#     for ch in word:
#         count+=1
#     word_len[word]=count
# print(word_len)


######################################################################
##sentence="in for loop initiolization and updation of looping variable is automated"
##sen=sentence.split()
##word={}
##for i in sen:
##    count=0
##    for j in i:
##        if j in 'aeiou':
##            count+=1
##        word[i]=count
##print(word)


 ###############   RANGE  ##################################
##############    BHAVESH INTERVIEW    ###################
##############    7 25-09 range    ###################
######################################################################
##num=5
##for i in range(1,num+1):
##    for j in range(i):
##        print(i,j)

######################################################################
num=5
for i in range(num,0,-1):
    for j in range(i):
        print('*',end=' ')
    print()
##

########################################################################
num=5
for i in range(1,num+1):
    for j in range(i):
        print('*',end=' ')
    print()
##

######################################################################
num=5

for i in range(1,num+1):
    
    print('* '*i)

##
######################################################################
##num=5
##
##for i in range(num,1,-1):
##    
##    print('* '*i)
##

######################################################################
##num=5
##for i in range(1,num+1):
##    print('  '*(num-i)+'* '*i)
##

######################################################################
##num=5
##for i in range(num,0,-1):
##    print('  '*(num-i)+'* '*i)    
##    
##
########################################################################
##num=5
##for i in range(1,num+1):
##    print(' '*(num-i)+'* '*i)
##
##
######################################################################
##num=5
##for i in range(num,0,-1):
##    print(' '*(num-i)+'* '*i)

######################################################################
##num=5
##for i in range(1,num):
##    print(' '*(num-i)+'* '*i)
##for i in range(num,0,-1):
##    print(' '*(num-i)+'* '*i)

        
        
