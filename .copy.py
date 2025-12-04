Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 30 in 30
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    30 in 30
TypeError: argument of type 'int' is not iterable
>>> 30 in (1,30)
True
>>> aple in aple
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    aple in aple
NameError: name 'aple' is not defined. Did you mean: 'tuple'?
>>> 'ap' in 'ap'
True
>>> [1,2] not in [1,2]
True
>>> 'ap' not in 'ap'
False
>>> [1,2] in [1,2]
False
>>> ls=[1,2,3]
>>> n=ls
>>> ls
[1, 2, 3]
>>> n
[1, 2, 3]
>>> ls.append(5)
>>> ls
[1, 2, 3, 5]
>>> n
[1, 2, 3, 5]
>>> ls.append(7,8)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    ls.append(7,8)
TypeError: list.append() takes exactly one argument (2 given)
>>> ls.append[7,8]
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    ls.append[7,8]
TypeError: 'builtin_function_or_method' object is not subscriptable
ls.extend(7,8)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    ls.extend(7,8)
TypeError: list.extend() takes exactly one argument (2 given)
ls=[1,2,3,[6,7]]
n=ls
ls
[1, 2, 3, [6, 7]]
n
[1, 2, 3, [6, 7]]
ls.append(4)
ls
[1, 2, 3, [6, 7], 4]
n
[1, 2, 3, [6, 7], 4]
ls[3].append(9)
ls
[1, 2, 3, [6, 7, 9], 4]
n
[1, 2, 3, [6, 7, 9], 4]
n=lst.copy()
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    n=lst.copy()
NameError: name 'lst' is not defined. Did you mean: 'ls'?
n=ls.copy()

n
[1, 2, 3, [6, 7, 9], 4]
ls
[1, 2, 3, [6, 7, 9], 4]
ls[3].append(10)

ls
[1, 2, 3, [6, 7, 9, 10], 4]
n
[1, 2, 3, [6, 7, 9, 10], 4]
ls.append(44)
ls
[1, 2, 3, [6, 7, 9, 10], 4, 44]
n
[1, 2, 3, [6, 7, 9, 10], 4]
import copy
n=copy.deepcopy(ls)
n
[1, 2, 3, [6, 7, 9, 10], 4, 44]
ls
[1, 2, 3, [6, 7, 9, 10], 4, 44]
ls.append(55)

ls
[1, 2, 3, [6, 7, 9, 10], 4, 44, 55]
n
[1, 2, 3, [6, 7, 9, 10], 4, 44]
ls[3].append(11
             )
ls
[1, 2, 3, [6, 7, 9, 10, 11], 4, 44, 55]
n
[1, 2, 3, [6, 7, 9, 10], 4, 44]
