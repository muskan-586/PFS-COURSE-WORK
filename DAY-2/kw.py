Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import keyword
print(keyword.kwlist)
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
print(keyword.kwlist)
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
kkk
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    kkk
NameError: name 'kkk' is not defined


printlen(keyword.kwlist)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    printlen(keyword.kwlist)
NameError: name 'printlen' is not defined
>>> print(len(keyword.kwlist))
35
>>> a=10
>>> b=100
>>> c=1000
>>> type(a)
<class 'int'>
>>> s=10.5
>>> m=39.3
>>> type(m)
<class 'float'>
>>> u=2+3j
>>> type(u)
<class 'complex'>
>>> k="muskan"
>>> k
'muskan'
>>> l=[1,2,3,4,5]
>>> l
[1, 2, 3, 4, 5]
>>> t=(a,b,c)
>>> t
(10, 100, 1000)
>>> t=(1,2,3)
>>> t
(1, 2, 3)
>>> type(t)
<class 'tuple'>
>>> t=(a,b,c)
>>> type(t)
<class 'tuple'>
>>> s={1,2,3,4}
>>> d={1:1,2:2,3:3}
>>> s
{1, 2, 3, 4}
>>> d
{1: 1, 2: 2, 3: 3}
