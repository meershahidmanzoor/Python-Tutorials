a=8
if(a%2==0):
    print("even")
    if a>5:
      print("greater")
    else:
      print("no")
else:
    print("odd")
i=2
a=int(input())
while i<a:
  if a%i==0:
      print("not prime")
      break
  i=i+1
else:
      print("prime")

a=int(input())
for i in range(2,a):
    if a%i==0:
     print("not prime")
     break
else:
    print("prime")
a= int(input("enter the no of which you want top get the factors"))
i=1

while i<=a:
   if a%i==0:
    print(i)
   i=i+1
a=int(input("enter any no of which you want to get the factorial of"))
i=1
fact=1
while i<=a:
  fact=fact*i
  i=i+1
print(fact)
a=4
b=3
print(a/b)
print(type(a/b))
list=[1,2,3,4,5]
sum=0
for i in range(0,5):
  sum=sum+list[i]
print(sum)
list=[1,2,3,4]
sum=0
for val in list:
 sum=sum+val
print(sum)
i=1
hcf=0
a=int(input("Enter the ist no"))
b=int(input("Enter the 2nd no"))
for i in range(a,b):
    if a%i==0 and b%i==0:
      hcf=hcf+i
      print(hcf)
 #.........#swaps..........)
def add(a,b):
  c=a+b
  return c

result=add(2,2)
print(result)
# factorial using swap
def fact(x):
  fact=1
  i=1
  while(i<=x):
    fact=fact*i
    i=i+1
  return fact
a=int(input("enter any number"))
result=fact(5)
print(result)
# lcm using swap
def lcm(a,b):
  max=a if a>b else b
  i=1
  while(1):
    if i%a==0 and i%b==0:
       lcm=i
       break
    else:
      i=i+1
  print(lcm)


x=int(input("enter fisrt no"))
y=int(input("enter 2nd no"))
lcm(x,y)

# decimal to binary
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

    # display calender using python
def calender(a,b,c):
   result=print(a,"/",b,"/",c)
   return result


day=int(input("enter day:"))
month=str(input("enter month:"))
year=int(input("enter year:"))
result=calender(day,month,year)
# print(result)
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

def swap(a,b):
  result=print(b,a)

x=int(input("enter first no"))
y=int(input("enter 2nd no"))
result=swap(x,y)
print(result)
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


def mod(a, b):
    c = a % b
    return c


while(1):
 print("enter the two numbers and operator as per format eg.a+b")
 x = int(input())
 ch = str(input())
 y = int(input())
 if ch == '+':
  result = sum(x, y)
  print(result)
 elif ch == '-':
  result = sub(x, y)
  print(result)
 elif ch == '*':
  result = mul(x, y)
  print(result)
 elif ch == '/':
  result = div(x, y)
  print(result)
 elif ch == '%':
  result = mod(x, y)
  print(result)
 else:
  print("math error")
