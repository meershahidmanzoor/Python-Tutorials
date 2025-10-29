#sum of n numbers:--->
n=int(input('enter any number'))
i=1
sum=0
while i<=n:
  sum=sum+i
  i=i+1
print(sum)
num=int(input("enter any no-->"))
while num>0:
  x=num%10
  print(x,end="")
  num=int(num/10)
num=int(input("enter no--->"))
temp=num
sum=0
while temp>0:
  x=temp%10
  sum=sum+x
  temp=int(temp/10)
print(sum)

#python h/w

f=lambda x:x*x
print(f(5))
g=lambda x:x*x*x
print(g(5))
nums=[1,2,3,4,5,6,23,54,75,97]
f=filter(lambda x:x%2==0,nums)
print(list(f))
name='shahid'
x=len(name)
i=5
while i>=0:
  x=name[i]
  print(x,end="")
  i=i-1

name='shahid'
x=len(name)
print(x)

#checking palindrome string
name=input("enter string---->")
if name[::-1]==name:
  print("palindrome")
else:
  print("not palindrome")


from array import array
arr=array('i',[])   
n=int(input("enter the size of n array"))
for i in range(n):
  x=int(input("enter next element"))
  arr.append(x)
print(arr)
element=int(input("enter the element you want to search-->"))
for i in arr:
  if i==element:
    print("found")
    break
else:
  print("not found")



#python program to print  prime numbers from 1-100
for i in range(2,100):
  for j in range(2,i):
    if i%j==0:
      break
  else:
    print(i)

number = int(input("Enter any number: "))

# prime number is always greater than 1
if number > 1:
    for i in range(2, number):
        if (number % i) == 0:
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")

# if the entered number is less than or equal to 1
# then it is not prime number
else:
    print(number, "is not a prime number")


'''num=int(input("enter any number"))
n=num
sum=0
while n>0:
    c=n%10
    sum=sum+(c*c*c)
    n=int(n/10)
if sum==num:
    print("amstrong")
else:
    print("not") 
n=int(input("enter no;--->"))
if n%2==0:
    if n>=2 and n<=5:
        print("not weired")   
    elif n>=6 and n<=20:
        print("weired")
    else:
        print("not weired")
else:
    print("weired") 
# nums=[1,2,3,4,5,6,7,8,9,10]
def f(a, b): return a+b  # lamba function in python


print(f(2, 3))


def f(a): return a*a


print(f(5))


def f(a, b): return a if a > b else b


print(f(10, 20))

nums = [1, 3, 5, 6, 8, 9, 2, 4, 7]
nums.sort()
print(nums)


def even(score):
    for i in score:
        if i % 2 == 0:
            print(i*i)
        else:
            print(i)


score = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even(score)

def seq(nums):
   for i in nums:
      if i%2==0:
          print(i) 
      else:
          print(i*i )
def sortt(nums):
    nums.sort()
    print(nums)  

        

str="python"
str[-6]='j'
print(str)'''
# swap two numbers
def swap(x,y):
    print(y,x)

a=int(input("enter first number--->"))
b=int(input("enter 2nd number---->"))
swap(a,b)

import math as m

a=int(input("enter any  number--->"))
while():
    result=m.sqrt(a)
    print("square root of ",a,"=",result)
    break
for i in range(0,6):
    for j in range(0,i+1):
       print("*",end="  ")
    print()

for j in range(3):
    for i in range(j+1):
     print("*",end=" ")
    print() 
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
   
for i in range(5):
    for j in range(5-i):
        print("*",end=" ")  
    print()
i=1       
for i in range(1,6):
    for j in range(1,7-i):
        print(j,end=" ")
    print()




