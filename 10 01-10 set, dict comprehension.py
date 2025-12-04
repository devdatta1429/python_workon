#########################################################################################
#########################         01-10-25       ########################################
#########################################################################################
##
###14 GET THE FOLLOWING OUTPUT FOR GIVEN input
##
##matrix = [[1, 2, 3],
##       [4, 5, 6],
##       [7, 8, 9, 10]]
##
##falted_matrix=[]
##for row in matrix:
##    for col in row:
##        falted_matrix.append(col)
##
##print(falted_matrix)
##
##
## ###List comprehension---------------------------------------------------------------------------
##print([col for row in matrix for col in row])
##
#########################################################################################
#########################         set comprehensions
######################### you have to write notes from photo
#########################################################################################
###1  wap
##
##sentence = "hello world welcome to python hello hi world welcome to python"
##
##abc=set()
##for i in sentence.split():
##    abc.add(i)
##print(abc)
##
####set comprehension---------------------------------------------------------------------------
##print({i for i in sentence.split()})
##
##
##
##
#########################################################################################
### 2 wapt extract non repreated even numbers from the tuple
##
##
##data= (1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10, 11, 12, )
##seet=set()
##
##for i in data:
##    if i%2==0:
##        seet.add(i)
##print(seet)
##
##
####set comprehension---------------------------------------------------------------------------
##  print({i for i in data if i%2==0})
##
##
##
##
#########################################################################################
###  3 wapt extract the set of the words from the given sentence if that word
### is repeated reverse it if the is not repeated keep it as it
##
##sentence = "hello world welcome to python hello hi world welcome to python"
##st= set()
##
##for word in sentence.split():
##    if sentence.count(word)==1:
##        st.add(word)
##    else:
##        st.add(word [::-1])
##
##print(st)
##
####set comprehension---------------------------------------------------------------------------
##print({word if sentence.count(word)==1 else word [::-1] for word in sentence.split()})        
##
##
##
##
#########################################################################################
###  4 
##data=([12,4,6,8],
##      (1,3,4,5),
##      {'apple','google','tcs'},
##      [1,2,3,4,5,76,8],
##      ('apple','ibm'))
##
##abc=set()
##for item in data:
##    for value in item:
##        if type(value)==str:
##            abc.add(value)
##print(abc)
####set comprehension---------------------------------------------------------------------------
####print({ value for item in data for value in item})
##
####set comprehension---------------------------------------------------------------------------
##print({ value for item in data for value in item if type(value)==str})
##
##
##
#########################################################################################
#########################        dict comprehensions
################################  you have to write notes from photo
#########################################################################################
##
##
#########################################################################################
### 1 building a dict of word and length pair
##
##sentence = "this is bunch of words"
##word_len={}
##
##for word in sentence.split():
##    word_len[word] = len(word)
##print(word_len)
##
#########################################################################################
### 2 flipping keys and value of the dictionary using dict comprehension
##
##d= { 'a': 1, 'b': 2, 'c': 3}
##
##flip_d={}
##
##for key in d:
##    flip_d[d[key]]=key
##print(flip_d)
##
#########################################################################################
#############################    03-10-2025     ####################################
#########################################################################################
### 3 counting the number of each character in a string
##sentence = "hello wrold welcome to python hello hii world welcome to python"
##sete={}
##
##for i in sentence:
##    sete[i]= sentence.count(i)
##print(sete)
##
####dict comprehension---------------------------------------------------------------------------
##print({ch:sentence.count(ch) for ch in sentence})
##
##
#########################################################################################
### 4 create a dictionary of word and its count pair from given string
##
##senten = "hello wrold welcome to python hello hii world welcome to python"
##sentence=senten.split()
##data={}
##for i in sentence.split():
##    data[i]= sentence.count(i)
##print(data)
##
####dict comprehension----------------------------------------------------------------------
###############check error#################################################
##  
##print({ch:senten.count(ch) for ch in senten.split()})
##
##
##
##
##
#########################################################################################
### 4 dictionary of char adn a scii value pair
##s = 'abcABC'
##
##abc={}
##for i in s:
##    abc[i]= ord(i)
##print(abc)
##
##################random example
##s = 'a,b,c,A,B,C'
##sed= s.split(',')
##print(sed)
##
####dict comprehension----------------------------------------------------------------------
##print({ch:ord(ch) for ch in s})
##
##
##
##
##
##
#########################################################################################
### 5 wapt to change the height of buildings from mtr to feet
##build={'a':828,'b':632,'c':601,'d':599,'e':554.5,'f':541.3}
##
##mtr={}
##for i in build:
##    mtr[i]= build[i]*3.28
##print(mtr)
####dict comprehension----------------------------------------------------------------------
##print({i: build[i]*3.28 for i in build})
##
##
##
##
##
##
#########################################################################################
### 6 creating dictionary of city and population pairs using dict comprehension
##city={'tokyo','delhi','mumbai','mumbai','pune'}
##population={'100','200','300','400','500'}
##abc={}
##
##for i,j in zip(city,population):
##        abc[i]= j
##print(abc)
##
####dict comprehension----------------------------------------------------------------------
##print({city:pop for city ,pop in zip(cities,population)})
##
##
##
##
#########################################################################################
####7. dictionary of country and dial codes pairs from list of data
##dial=[
##    (86,'china'),
##    (91,'india'),
##    (1,'usa'),
##    (55,'brazil')]
##
##abc={}
##for i,j in dial:
##    abc[j]=i
##print(abc)
##
######dict comprehension----------------------------------------------------------------------
##print({j:i for i,j in dial})
##
##
##
##
##
#########################################################################################
#### 8 building a dictionary whose price value is more than 200
##
##prices={
##    'ACME':45.23,
##    'AAPL':612.78,
##    'IBM':205.55,
##    'HPQ':37.20}
##abc={}
##for i in prices:
##    if prices[i]>200:
##        abc[i]=prices[i]
##print(abc)
##
####dict comprehension---------------------------------------------------------------------------
##print({com:prices[com] for com in prices if prices [com]>200})
##
##
##
##
##
##
#########################################################################################
## 9 wapt to collect user entered username, password and append into list
##
##user = 'pyspider'
####passw = 'py@123'
##
##user= input('enter your name')
##passw= input('enter your password')
##database =[]
##
##database.append({'user':user,'passw':passw})
##print(database)
##
##for users in database:
##    for user in users:
##        if users[user] not in database:
##            database.append({'user':user,'passw':passw})
##print(database)
##
##
##
##
##
#########################################################################################
#################### define #################################################
##database =[]
##
##def registration(user_name,password):
##    database.append({'user_name':user_name,'password':password})
##    return database
##print (registration('dev','dev@123'))
##
##def greet():
##    print('hello world')
##g=greet()
##
##def greeting(name):
##    print(f'hello{name}')
##gt=greeting('yash')
##
##def add():
##    a=int(input('enter the value of a'))
##    b=int(input('enter the value of b'))
##    return a+b
##print(add())
##
##def mul(a,b,c):
##    return a*b*c
##print(mul(1,2,3))
##
#########################################################################################
#########################################################################################
########################################################################################
### limitation of comprehension  
### 1 comprehension will going to perform as per syntax of python only
### 2 it only support for muttable data type
### 3 we can't able to use  while loop, elif , or any
###   variable assignment inside the comprehension
##
##
