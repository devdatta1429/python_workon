#######################################################################################
### 1.Write a program to print list of numbers between the range 1 to 20.
# lst= []
# for i in range (1,21):
#    lst.append(i)
# print(lst)

# ###List comprehension---------------------------------------------------------------------------
# print([i for i in range (1,21)])
# print(list(range(1,21)))




#######################################################################################
### 2.WAPTP list of charactor in given string, 

# greet = 'Hello World'
# lst =[]

# for i in greet:
#    lst.append(i)
# print(lst)

# ###List comprehension---------------------------------------------------------------------------
# lst =([i for i in greet])
# print(lst)



#######################################################################################
### 3.WAPTP list of square numbers,which are present given list,numbers = [1,2,3,4,5]

# numbers = [1,2,3,4,5]
# lst =[]

# for i in numbers:
#    lst.append(i*i)
# print(lst)

# ###List comprehension---------------------------------------------------------------------------
# lst =([i**2 for i in numbers])
# print(lst)



#######################################################################################
### 4. Building a list of first_name and last_name from full_names
# fullnames = ["steve jobs", "bill gates", "john doe", "tim cook"]

# fname = []
# lname = []

# for i in fullnames:
#    fname.append(i.split()[0])
#    lname.append(i.split()[1])
# print(fname)
# print(lname)

# ###List comprehension---------------------------------------------------------------------------
# fullname = ["steve jobs", "bill gates", "john doe", "tim cook"]
# print([i.split()[0] for i in fullname])
# print([i.split()[1] for i in fullname])

#######################################################################################
### 5 #5.list of even numbers between range of 1 to 20

# a=[]
# for i in range(1,21):
#    if i%2==0:
#        a.append(i)
# print(a)

# ###List comprehension---------------------------------------------------------------------------
# print([i for i in range(1,21) if i%2==0])


#########################################################################################
### 6.WAPTP a list of palindromes from given list.
# names =['steve','eve','john','anna','stella','bob']

# list=[]
# for i in names:
#    if i == i[::-1]:
#        list.append(i)
# print(list)


# ###List comprehension---------------------------------------------------------------------------
# names =['steve','eve','john','anna','stella','bob']
# print([i for i in names if i == i[::-1]])


#########################################################################################
### 7.Filtering out those names which are less than 6 characters
# names = ['apple', 'google', 'yahoo', 'gmail', 'flipkart', 'instagram', 'microsoft']

# list=[]
# for i in names:
#    if len(i)< 6 :
#        list.append(i)
# print(list)

# ###List comprehension---------------------------------------------------------------------------
# print([i for i in names  if len(i)< 6])


#########################################################################################
###8. Filtering all the languages which starts with 'p'
# languages = ['Python', 'Java', 'Perl', 'PHP', 'Python', 'JS', 'C++', 'JS', 'Python', 'Ruby']

# list=[]
# for i in languages:
#    if i.startswith('P'):
#        list.append(i)
# print(list)

# ###List comprehension---------------------------------------------------------------------------
# print([i for i in languages if i.startswith('P')])


#########################################################################################
###9. Build a list with only even with even length string
# names = ['apple', 'google', 'yahoo', 'facebook', 'yelp', 'flipkart', 'gmail', 'instagram', 'microsoft']


# ###List comprehension---------------------------------------------------------------------------
# print([i for i in names if len(i)%2==0])


#########################################################################################
####10. Reverse the item of a list if the item is of odd length string otherwise keep the item as is!.
# names = ['apple', 'google', 'yahoo', 'facebook', 'yelp', 'flipkart', 'gmail', 'instagram', 'microsoft']

# ###List comprehension---------------------------------------------------------------------------
# print([i[::-1] if len(i)%2==1 else i for i in names  ])



#########################################################################################
####11.reverse the item of list only if it is string,otherwise keep as is.
# data = ['hello', 123, 1.2, 'world', True, 'python']

# ###List comprehension---------------------------------------------------------------------------
# print([i[::-1] if type(i)==str else i for i in data ])



#########################################################################################
###12. ADD the item of two list using zip.
# a = [1,2,3,4]
# b = [5,6,7,8]

# for i,i2 in zip(a,b):
#     print(i+i2)

# ###List comprehension---------------------------------------------------------------------------
# print([i+i2 for i,i2 in zip(a,b)])


#########################################################################################
###13 Raise to the power of list index
##ind=[1,2,3,4,5]
##
##
#####List comprehension---------------------------------------------------------------------------
##print([ind[i]**i for i in range(len(ind))])
##

