from re import  findall,sub
##s1 ='the theory of relativity by the yallesh'
##s2 = findall('the',s1)
##print(len(s2))
#--------------------------------------=-==-=-=-==-=-=-=-=-
##if 'the' in s1:
##    print('ture')
##print(list(s1.split( )))

#--------------------------------------=-==-=-=-==-=-=-=-=-
##s2 = "the dragging belly indicates your cat is to fat"
##print(findall('cat',s2))


#--------------------------------------=-==-=-=-==-=-=-=-=-
#matches both "Smith" and "smith"

##s6= 'smith and balckSmith'
##print(findall('[Ss]mith',s6))
##
###--------------------------------------=-==-=-=-==-=-=-=-=-
##s = 'many people mistakenly write saperate instead of separate'
##print(findall('s[ae]p[ae]rate',s))


#--------------------------------------=-==-=-=-==-=-=-=-=-
#match any one character om the character set (either 'aeiou')
##s7 = 'hello how are you doing anna'
##print(findall('[aeiou]', s7))

#matching the number between 0-9
##s8= 'the cost of book is Rs.100 to 259'
##print(findall('[0-9]',s8))

#matches only lower case letters
##s10='hello HOW ARE YOU'
##print(findall('[a-z]',s10))
##
##s11='hello HOW ARE YOU'
##print(findall('[A-Z]',s11))
##
##s12='hello HOW ARE YOU'
##print(findall('[A-Za-z]',s12))


#count total n umbers of upper casae and lower case letters
##sentence = "Hello World Welcome To Python"
##print(len(findall('[a-z]',sentence)))
##print(len(findall('[A-Z]',sentence)))


# write a program to count the number of the white spaces in agiven strring
##sentence = "Hello World Welcome To Python"
##print(findall(r'\s',sentence))
##
##
### match one or more occurances of "n" between two "a"'s
##s13= 'annnnnna'
##print(findall('an+a',s13))


### matches any digit between 0-9 as long as there is a match
##s14='The cost of the book is Rs.100 & the book2 is Rs.23 to 9870'
##print(findall('[0-9]+',s14))

# matches lower case alphabets between as long as there is a match
##s15="hello worLD Welcome To Python Programming Pyt123on"
##print(findall('[a-z]+',s15))


# --------------------------------------------------------------------------
# Sum all the numbers in the below string.
# --------------------------------------------------------------------------
##word = "Pytho12nReg567exp2" # 1 + 2 + 5 + 6 + 7 + 2
##print(sum(map(lambda digit:int(digit), findall ('[0-9]',word))))
###------------------------
##lst_digit= findall('[0-9]',word)
##total =0
##for digit in lst_digit:
##   total+=int(digit)
##print(total)
##
###---------------------
### Adding 12 + 567 + 2
##
##print(sum(map(lambda digit:int(digit), findall ('[0-9]+',word))))
##
# --------------------------------------------------------------------------
# Meta Character "?" (matches 0 or 1 occurance of previous expression)
# --------------------------------------------------------------------------
##s16="what color do you like ,yellow colour or red color "
##print(findall('colou?r',s16))


##s18='http://www.apple.in and https://www.google.com'
##print(findall('https?',s18))
##
##
##s19="Jul the 6th day to July the 26th day "
##print(findall('July?',s19))

# --------------------------------------------------------------------------
# Negation "^"
# --------------------------------------------------------------------------
# Matches everything apart from numbers between 0-9
s20='The cost of the book is Rs.100'
#print(list(findall(r'[^0-9]',s20)))



# Matches everything apart from alphabets 'a', 'b', 'c' and 'd'
#print((findall(r'[^abcd]',s20)))

# Matches everything apart from numbers between 0-9
s21='The cost of the book is Rs.100'
#print((findall(r'[^abcd]',s21)))


# Match only those characters excepts digits
word = '@hello12world34welcome!123'
#print((findall(r'[^abcd]',word)))


# Count the number of special characters in the below string
#sentence = 'hello@world! welcome!!! Python$ hi26 how are you & where are you?'
#print(findall(r'[^A-Za-z0-9\s]',sentence))
# -------------------------------------------------------------------------------------------------
# Starts with "^" and ends with "$"
# -------------------------------------------------------------------------------------------------
s22='Hello world and hello bhavesh tata bye see you gn bye'
##print(findall('^Hello',s22))
##print(findall('bye$',s22))

# string starts with "hello" and ends with "hello" (meaning exactly one word is allowed in the str)
WB= "what a day beautiful day today is"#extact day
##print(findall(r'\bday\b',WB))





# -------------------------------------------------------------------------------------------------
# Word Boundary (\b) The expression should be a word boundry 
# (Transition between non-word character to word character or word character to non-word character)
# ------------------------------------------------------------------------------------------------

# ends with word boundry

# starts and ends with word boundry

# Regular expression which matches words that starts with "h"
s23='hello world hi hello universe how are you happy birthday'
#print(findall(r'\bh[a-z]+',s23))


# Regular expression which matches words that starts with "P or J"
s24='Python is a programming language_Python is easier than Java'
#print(findall(r'\b[PJ][a-z]+',s24))


# Regular expression which matches words that ends with "y"
s25='hello world hi hello universe how are you happy birthday feeling very sleepy flying'
##print(findall(r'[a-z]+y\b',s25))



# print only those words starting with vowel character
sentence = "hello hi american english and indian ocean united states"
#print(findall(r'\b[aeiou][a-z]+',sentence))




# Matches only Capital Letter words
s26="This is PYTHON programming LANGUAGE and REGEX"
##print(findall(r'\b[A-Z]+\b',s26))




# Matches only lower case words
s27="This is PYTHON programming LANGUAGE and REGEX"
#print(findall(r'\b[a-z]+',s26))


# ------------------------------------------------------------------------------------------------------------
# Count the number of white spaces in the file
from time import sleep

files=(r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\sample A13.log")
def findall_pattern(path,pattern):
    Sum=0
    with open (path) as file:
        for line in file:
            Sum+=len(findall(pattern,line))
    return Sum
##print(findall_pattern(files,r'\s'))

# -------------------------------------------------------------------------------------------------------
# Count the number of Capital Letter words in the file
#print(findall_pattern(files,r'\b[A-Z]+'))


# -------------------------------------------------------------------------------------------------------
# Count the number of INFO, TRACE, WARNING, EVENT messages in the file
##print(f'Total number of Info messages in the file: {findall_pattern(files,"INFO")}')
##print(f'Total number of Info messages in the file: {findall_pattern(files,"TRACE")}')
##print(f'Total number of Info messages in the file: {findall_pattern(files,"WARNING")}')
##print(f'Total number of Info messages in the file: {findall_pattern(files,"EVENT")}')

# -------------------------------------------------------------------------------------------------------
# Matches all digits
# -------------------------------------------------------------------------------------------------------
sd="654 this string is starting with 12 and ending with numbers 289423784612 890"

# Matches whole numbers
##print(findall(r'\d+',sd))


# Matches sequence of all 3 digit pattern
##print(findall(r'\d{3}',sd))

# Matches exactly 3 digit numbers
##print(findall(r'\b\d{3}\b',sd))

# Matches the string that ends with 3 digit number
##print(findall(r'^\b\d{3}\b',sd))
##print(findall(r'\b\d{3}\b$',sd))

# Matches excatly 6 digit numbers
sd1='Pincode of Bangalore is 560001 and the number is 1234567890'
#print(findall(r'\b\d{6}\b',sd1))

# Matches the string that starts with 3 digit number
sd3="654 this string is starting with and ending with numbers 289423784612"




# Phone Number pattern (4DIGITS-3DIGITS-3DIGITS)
##phno=['456-9832-098','123-4567-789','5634-521-485']
##
##for ph_no in phno:
##    print(findall(r'\d{4}-\d{3}-\d{3}',ph_no))



# matching only 800 and 900 numbers
##phno=['4569832098','5234567789','6634521485']
##
##for ph_no in phno:
##    print(findall(r'[56]\d{9}',ph_no))



# Extract only 4 digit numbers from the string
##sd4="Copyright 1998. All rights reserved 1187 1985 2023 06"
##print(findall(r'\d{4}',sd4))
##print(findall(r'19\d{2}',sd4))
##


# Regular Expression - PAN Number
sentence = "my pan number is ABCDE1234X and the other number is XYZTR3104J id is 123XYZTR3104J89"
#print(findall(r'\b[A-Z]{5}\d{4}[A-Z]\b',sentence))




# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# -------------------------------we will see on monday------------------------
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------







# Regular expression for matching only 3 letter words in the given string
sentence = "hello hi how are you what is your name he is older than me how old are you"
# o/p ['how', 'are', 'you', 'how', 'old', 'are', 'you']
##print(findall(r'\b[a-z]{3}\b',sentence))

# --------------------------------------------------------------------------
# Meta Character "*" (matches 0 or more occurances of previous expression)
# --------------------------------------------------------------------------

# Regular expression for matching the words which starts with "he"
sentence = "he helps the community and he is the hero of the day"
##print(findall(r'\bhe[a-z]*\b',sentence))





# -------------------------------------------------------------------------------------------------------
# Groups ( )
# -------------------------------------------------------------------------------------------------------------
# Matches either "python" or "java"
py='python and java are object oriented'
print(findall('python|java',py))


# Regular expression for matching the words which either starts with "he" or "se"
sentence = "he helps the community and he is the hero of the day she sells sea shells on the sea shore"
print(findall(r'(\bhe[a-z]*\b|\bse[a-z]8\b)',sentence))
print(findall(r'(?:\bhe|se)[a-z]*\b',sentence))



# Match only those lines that were logged in year 98 
# Regular Expression - YYYY-MM-DD date format
_dates = ['2019-01-02', '2019-13-02', '2019-12-26', '26-08-2019', '20-19-20', '2019-12-31', '2019-12-32']
##for date in _dates:
##    print(findall(r'\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[0-1])',date))
##          print(findall(r'\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|1[0-9]|2[0-9]|3[0-1])',date))



# Regular Expression - 24hr time format
##_formats = ['00:00:00', '23:59:59', '24:00:00', '1:59:20', '12:9:10', '10:20:8']
##for date in _formats:
##    print(findall(r'(?:[01]\d|2[0-3]):(?:[0-5])\d:(?:[0-5]\d)',date))
##
##


# ------------------------------------------------------------------------------------------------------------
# escaping meta characters
# ------------------------------------------------------------------------------------------------------------
# Count the number of occurances of question marks ("?") in the below string
line = "hello there.. how are you? how is it going?? what are you doing? ... "
print(len(findall(r'\?',line)))



# Count the number of occurances of dots(".") in the below string
line = "hello there..... how are you? how is it going?? what are you doing? ... "
print(len(findall(r'\.',line)))



# Count the number of occurances of stars ("*") in the below string
line = "hello there..... how are you? *** how is it going?? what * are you  ** doing? ... "
print(len(findall(r'\*',line)))






#---------------------------------------------------------------------------------------
# Replacing patterns
# ------------------------------------------------------------------------------------------------------
# Replace all vowels with "*"
sentence = "hello world welcome to python"
#print(sub('[aeiou]','@',sentence))


# Replace all occurances of digits with "*"

# Replace all occurances of special characters with "*"
sentence = 'hello#$%world welcome@!#$%to python*&^%'
##print(sub('[^A-Za-z0-9\s]','*',sentence))


#Replace "And" with "&"
sentence = "Java and Python are programming languages"
print(sub('and','&',sentence))

# ------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------------------
# Replace whitespaces with newline character in the below string
sentence = "Hello world welcome to python"
print(sub(r'\s','\n',sentence))
# ------------------------------------------------------------------------------------------------------------
# -------------------------------------------------------------------------------------------------------
# dot "." matches with everything
# ------------------------------------------------------------------------------------------------------
