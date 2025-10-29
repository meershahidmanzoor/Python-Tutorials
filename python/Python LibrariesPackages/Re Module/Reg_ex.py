import re
text=input("Enter any string:->")
flag=1
if  not  re.search("[A-Z]",text):
        flag=0
elif not re.search("[a-z]",text):
        flag=0
elif not re.search("[0-9]",text):
        flag=0
else:
        flag=1

if  flag==1:
        print("Valid string entered")
else:
        print("Invalid string entered")
