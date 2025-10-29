import re
print("password length=6-12 characters")
print("it must contain atleast:\n1.uppercase\n1.lowercase\n1.number\n1.symbol")
password=input("enter password:->")
length=len(password)
flag=1
if length<6 and length>12:
    flag=0
elif not re.search("[a-z]",password):
    flag=0
elif not re.search("[0-9]",password):
    flag=0
elif not re.search("[A-Z]",password):
    flag=0
elif not re.search("[!@#$&]",password):
    flag=0
else:
    flag=1
if flag==1:
    print("valid password:",password)
else:
    print("invalid!plese re-enter")

 
    