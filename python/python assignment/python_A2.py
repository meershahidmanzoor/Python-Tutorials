# hcf using function
def hcf(a,b):
  min=a if a<b else b
  i=1
  while(i<=min):
    if a%i==0 and b%i==0:
       hcf=i
    i=i+1
  print(hcf)
      
       
x=int(input("enter fisrt no"))
y=int(input("enter 2nd no"))
hcf(x,y) 


 
# lcm using function
def lcm(a,b):
  max=a if a>b else b
  while(1):
    if max%a==0 and max%b==0:
       lcm=max
       break
    else: 
      max=max+1
  print(lcm)
      
       
x=int(input("enter fisrt no"))
y=int(input("enter 2nd no"))
lcm(x,y) 


 
#DECIMAL TO BINARY,HEXADECIMAL,OCTAL
def bina(a):
   binary= bin(a)
   return binary
def hexa(a):
   hexadecimal=hex(a) 
   return hexadecimal
def octa(a):
   octa=oct(a) 
   return octa

x = int(input("enter any number"))
binary=bina(x)
print("binary of",x,"is",binary)
hexadecimal=hexa(x)
print("hexadecimal of",x,"is",hexadecimal)
octa=octa(x)
print("octal of",x,"is",octa)

 




# simpe calculator using python

def sum(a, b):
    c = a+b
    return c

def sub(a, b):
    c = a-b
    return c

def mul(a, b):
    c = a*b
    return c

def div(a, b):
    c = a/b
    return c

print("1.addition \n2.subtraction \n3.multiplication \n4.divsion")
while(1):
 ch = int(input("enter your choice")) 
 if ch == 1:
    x = int(input("enter your first no"))
    y = int(input("enter your 2nd no"))
    result = sum(x, y)
    print(result)
 elif ch == 2:
    x = int(input("enter your first no"))
    y = int(input("enter your 2nd no"))
    result = sub(x, y)
    print(result)
 elif ch == 3:
     x = int(input("enter your first no"))
     y = int(input("enter your 2nd no"))
     result = mul(x, y)
     print(result)
 elif ch == 4:
     x = int(input("enter your first no"))
     y = int(input("enter your 2nd no"))
     result = div(x, y)
     print(result)
 else:
    print("invalid choice")




 
#display calender using python

import calendar
yy=2020
mm=10
print(calendar.month(yy,mm))


 



