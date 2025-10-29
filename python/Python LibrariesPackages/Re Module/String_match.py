from typing import Pattern


import re
#[] . ^ $ * + ? {} () \ |
string=input("Enter any string for matching:->")
Pattern= "^a..b$"
if re.match(Pattern,string):
    print("Matched")
else:
    print("Not matched")

string=input("Enter any string for matching:->")
Pattern= "[abc]"
if re.match(Pattern,string):
    print("Matched")
else:
    print("Not matched")


#[]-----is used to find or match the characters with given range
string=input("Enter any string for matching:->")
Pattern= "[a-z]"
x=re.findall(Pattern,string)
print(x)

text=input("Enter any string:->")
x=re.findall("[a,e,i,o,u]",text)
print(x)

#\d-----is used to get all numeric elements from given string
text=input("Enter any string:->")
Pattern="\d"
x=re.findall(Pattern,text)
print(x)

#check whether any string starts & ends with given characters,also ... gives no of letters
text=input("Enter any string:->")
Pattern="w...d"
if re.match(Pattern,text):
    print("yes")
else:
    print("No")

text=input("Enter any string:->")
Pattern="h...o"
x=re.findall(Pattern,text)
print(x)

text=input("Enter any string:->")
Pattern="^h"
x=re.findall(Pattern,text)
if x:
    print("yes")
else:
    print("no")

text=input("Enter any string:->")
Pattern="o$"
x=re.findall(Pattern,text)
if x:
    print("yes")
else:
    print("no")

text=input("Enter any string:->")
Pattern="^h...o$"
x=re.findall(Pattern,text)
if x :
    print("yes")
else:
    print("no")


#to check whether an exp.starts and ends with given characters,* to check zero or more occurances
text=input("Enter any string:->")
Pattern="^h.*o$"
x=re.findall(Pattern,text)
if x :
    print("yes")
else:
    print("no")

#to check whether an exp.starts and ends with given characters,+ to check one or more occurances
text=input("Enter any string:->")
Pattern="^h.+o$"
x=re.findall(Pattern,text)
if x :
    print("yes")
else:
    print("no")

#to check whether an exp.starts and ends with given characters,? to check zero or one occurances
text=input("Enter any string:->")
Pattern="^h.?o$"
x=re.findall(Pattern,text)
if x :
    print("yes")
else:
    print("no")

#Search for a sequence that starts & ends with given charcters followed excactly given no. of characters
text=input("Enter any string:->")
Pattern="^h.{3}o$"
x=re.findall(Pattern,text)
if x :
    print("yes")
else:
    print("no")

#either /or present in given string
text=input("Enter any string:->")
Pattern="hello|hi"
x=re.findall(Pattern,text)
if x :
    print("yes")
else:
    print("no")
'''
\d-----any decimal digit [0-9]

\D-----any character that is not a decimal digit

\s----any whitespace character

\S----any character that is not whitespace

\w----any word character (underscore or alphanumeric character)

\W-----any non-word character (not underscore or alphanumeric)
'''



help(re)

