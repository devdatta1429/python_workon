# 1 wapt given number is palindrome or not
##data=int(input('enter your number'))
##if str(data)==str(data)[::-1]:
##            print('yes')
##else:
##    print('no')

###################################################################
# 2. wapt check given num is palindrome or not without typecasting
##num=123
##
##rev=0
##
##i=num
##
##while i!=0:
##    last_digit=i%10
##    rev=rev*10+last_digit
##    i=i//10
##if num==rev:
##    print('yes it it pallindrome')
##else:
##    print('no it is not')

####################################################################
# 3 wapt print dict of word and its count, pair from given sentence

##sen='hello world welcome to python hello world welcome to python'
##words=sen.split()
##word_len={}
##
##i=0
##while i<len(words):
##    word_len[words[i]]=words.count(words[i])
##    i +=1
##print(word_len)


##sen='hello world welcome to python hello world welcome to python'
##words=sen.split()
##word_len={}
##
##i=0
##while i<len(words):
##    if words[i] not in word_len :
##        word_len[words[i]]=1
##    else:
##        word_len[words[i]] +=1
##    i += 1
##print(word_len)


####################################################################

# 4 wapt get dictionary of words and length pairs from given sentence
##sen= 'hello world welcome to hello python'
##words=sen.split()
##word_len={}
##
##i=0
##while i<len(words):
##    word_len[words[i]]=len((words[i]))
##    i +=1
##print(word_len)

####################################################################
#wapt get following output from given input
words = ['IBM','TCS','TYSS']
wordlen=set()

i=0
while i<len(words):
    j=0
    while j<len(words[i]):
        wordlen.add(words[i][j])
        j+=1
    i+=1
print(wordlen)
