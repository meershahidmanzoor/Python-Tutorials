"""#display calender using python
import calendar
yy=2020
mm=10
print(calendar.month(yy,mm))


#area of rectangle using python
length=int(input("enter thr length of rectangle---->"))
width=int(input("enter th width of rectangle------->"))
area=length*width
print("area of rectangle=",area)


import math as m
#area of circle
radius=int(input("enter the radius of circle"))
area=m.pi*m.pow(radius,2)
print("area of circle=",area)


#sum of digits of a number
num=int(input("enter any 3-digit number--->"))
sum=0
while num>0:
    x=num%10
    sum=sum+x
    num=int(num/10)
print("sum of digits=",sum)
#check even or odd 
num=int(input("enter any number--->"))
if num%2==0:
    print(num,"is even")  
else:
    print(num,"is odd")


#display prime numbers from 1-100
i=2
j=2
n=int(input("enter range"))
for i in range(2,n):
    for j in range(2,i):
        if (i%j)==0:
           break
    else:
        print(i)
def fact(m) :
    fact=1;
    for i in range(1,m):
        fact=fact*i
        return fact
    
    
 #display grades of a student in python            
marks=int(input("enter your marks--->"))
if marks>=70 and marks<=100:
    print("A-grade")  
elif marks>=60 and marks<70:
    print("B-grade")
elif marks>=50 and marks<60:
    print("C-grade")                
elif marks>=40 and marks<50:
    print("D-grade")             
else:
    print("Fail")"""

#factorial of a no using function
def fact(a):
   fact = 1
   i = 1
   while i <= a:
      fact = fact*i
      i = i+1
   return fact




num = int(input("enter any num--->"))
result = fact(num)
print("factorial of",num,"is",result)

def fact(x):
    i=1
    f=1
    for i in range(1,x+1):
        f=f*i
        i=i+1
    return f

a=int(input("Enter a number:"))
r=fact(a) 
print("factorial of number is",r)

#fibonacci series:
num=int(input("enter the number of terms--->"))
n1=0
n2=1
print(n1,n2," ",end="")
i=2
while i<=num:
    n3=n1+n2
    print(n3," ",end="")
    n1=n2
    n2=n3
    i=i+1
