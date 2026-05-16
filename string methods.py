Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #upper()
>>> a="codegnan"
>>> a.upper()
'CODEGNAN'
>>> b="HELLO"
>>> b.lower()
'hello'
>>> a="python course"
>>> a.upper("p")
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.upper("p")
TypeError: str.upper() takes no arguments (1 given)
>>> a[0].upper()
'P'
>>> a.capitalize()
'Python course'
>>> a.title()
'Python Course'
>>> b="i am in class"
>>> a.title()
'Python Course'
>>> b."i am in class"
SyntaxError: invalid syntax
>>> b.title()
'I Am In Class'
>>> #conditions of strings
>>> a="code"
>>> a.isupper()
False
>>> a.islower()
True
>>> a.isalpha()
True
>>> b="code gnan"
>>> b.isalpha()
False
>>> c="codegnan"
>>> c.isalpha()
True
d="tulasi"
d.startswith()
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    d.startswith()
TypeError: startswith expected at least 1 argument, got 0
d.startswith("t")
True
d.endswith("i")
True
e="tulasi123"
e.isalnum()
True
e.isdigit()
False
f="1234"
f.isdigit()
True
e.isaldigit()
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    e.isaldigit()
AttributeError: 'str' object has no attribute 'isaldigit'. Did you mean: 'isdigit'?
#split()
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="i am learning python"
b.split()
['i', 'am', 'learning', 'python']
#join()
a="vij","hyd","vzg"
"".join(a)
'vijhydvzg'
" ".join(a)
'vij hyd vzg'
#concatination
#concatenation()
a="python"
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course
firstname="tulasi"
lastname="ravuri"
print(firstname+lname)
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    print(firstname+lname)
NameError: name 'lname' is not defined
print(firstname+lastname)
tulasiravuri
print(firstname+" "+lastname)
tulasi ravuri
print(firstname.title()+" "+lastname.title())
Tulasi Ravuri
print(firstname+" "+lastname).title()
tulasi ravuri
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    print(firstname+" "+lastname).title()
AttributeError: 'NoneType' object has no attribute 'title'
KeyboardInterrupt
print(firstname+" "+lastname).title())
SyntaxError: unmatched ')'
print((firstname+" "+lastname).title())
Tulasi Ravuri
#formatting
a=2
b=4
print
<built-in function print>
print("the sum is",a+b)
the sum is 6
print("the sum is,a+b")
the sum is,a+b
b="city"
print("the city is" ,b)
the city is city
c="vija"
print("the city is",c)
the city is vija
#.formate()
a="motu"
b="patlu"
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu
print("hello {}\n hello {}".format(a,b))
hello motu
 hello patlu
#fstring
 
a="chota"
b="bheem"
print(f"hello {a}{b}")
hello chotabheem
print(f"hello {a}hello {b}")
hello chotahello bheem
print(f"hello {a} hello {b}")
hello chota hello bheem
a=4
b=5
print("mul {}{}".format(a*b))
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    print("mul {}{}".format(a*b))
IndexError: Replacement index 1 out of range for positional args tuple
print("mul {a}{b}".format(a*b))
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    print("mul {a}{b}".format(a*b))
KeyError: 'a'
print("the product is {}".formate(a*b))
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    print("the product is {}".formate(a*b))
AttributeError: 'str' object has no attribute 'formate'. Did you mean: 'format'?
a=3
b=4
print("the product is {}".format(a*b))
the product is 12
print(f"the product is{a*b}")
the product is12
a=2
b=3
c=4
print("the product is {}".format{c})
SyntaxError: invalid syntax. Perhaps you forgot a comma?
#with variable
a=2
b=3
c=4
print("the product is {}".format(c))
the product is 4
print(f"the product is {c}")
the product is 4
