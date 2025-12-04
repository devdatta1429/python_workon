

### break
### break
################################################################

###wapt print uppercase alphabets upto user specified charctres using continue,
###if user is not specified any character it should print A to Z

##a= input("enter yur char")

##for pi in range(ord('A'),ord('Z')+1):
##    print(chr(pi))
##    if a==chr(pi):
##        break
#
##i=ord('A')
##while i<=ord('Z'):
##    print(chr(i))
##    if a==chr(i):
##        break
##    i+=1


##################################################################
#### 1 wap only first uppercase charcter from given string
##a="Hello World"
##
##for i in a:
##    if i.isupper():
##        print(i)
##        break


##################################################################
#### 2 wap to print the smallest diviser of given number
##num=int(input("enter num"))
##
##for i in range (2, num+1):
##    if num%i==0:
##        print(i)
##        break


################################################################
### 3 wap to print the initial index of given charater present inside the given string

##st='hello hel'
##char='l'
##for i in range (len(st)):
##    if st[i]==char:
##        print(i)
##        break






### continue
### continue

################################################################
##  for loop
####wapt print numbers a from 1 to 10 excluding 3 and 7
##for i in range (1,11):
##    if i in (3,7):
##        continue
##    print(i)
####
####
##i=1
##while i<11:
##    if i in (3,7):
##        i+=1
##        continue
##    print(i)
##    i+=1

################################################################
### 1 wap to rpint from 1 to 11 by skipping number 6 and 9

##for i in range(1,12):
##    if i in (6,9):
##        continue
##    print(i)

################################################################
### 2 wap to extract all even numbers between the range of 1 to 50 by using continue
##evens=[]
##
##for i in range(1,51):
##    if i%2!=0:
##        continue
##    evens.append(i)
##    print(i)

################################################################
### 3 wap to extract all the data items present at odd index in a given list
##a = [0,1, 2, 3, 4 ,5, 6,"hello","hai"]
##
##for i in range(len(a)):
##    if i%2==0:
##        continue
##    print(a[i])







### pass
### pass
################################################################
### 1 wap to run to loop continuesly untill user enters proper password
##give_pass='Pysp112'
##
##
##while True:
##    char = input('enter your pass')
##    if char==give_pass:
##        print("congratulations")
##        break
########## break ######################################################
########## take aadesh notes ######################################################
################################################################

### 2 wap to guess the number

##n =50
##
##while True:
##    char = int(input('enter your pass'))
##    if n < char:
##        print("enter less num")
##    elif n > char:
##        print("enter greter num")
##    else:
##        print("num is equal")
##        break
##    
    
