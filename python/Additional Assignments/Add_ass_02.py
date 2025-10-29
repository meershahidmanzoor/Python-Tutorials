#Question No:1
'''def fact(num):
    if num==1 or num==0:
        return 1
    else:
        return (num*fact(num-1))
print(fact(5))'''





'''def fib(i):
    if i==0:
        return 0
    if i<=1:
        return i
    else:
        return (fib(i-1)+fib(i-2))
x=int(input("Enter the number of terms:-"))
if x<1:
    print("Enter positive number")
else:
    for i in range(x):
         s=fib(i)
         print(s,end=" ")'''

'''num=12321
num=str(num)
x=num[::-1]
print(x)
import numpy


num1=numpy.array([3,7,2])
num2=numpy.array([5,3,9])
nums3=num1*num2
print(numpy.sum(nums3))

import numpy


num=[2,4,1,5]
mylist=[]
for i in range(len(num)-1):
    num1=num[i]*10+num[i+1]*1
    mylist.append(num1)
print(mylist)
mylist=numpy.array(mylist)
print(numpy.sum(mylist))

num=25
sq=25*25
print(sq)
s_num=str(num)
s_sq=str(sq)
l_num=[]
l_num.extend([s_sq[-2],s_sq[-1]])
print(l_num)
s_num=list(s_num)
print(l_num)
if l_num==s_num:
    print("True")

import numpy as np
myarray=np.array([1.0+2.j,2.+3.j,3+4.j,4+1.j,5.+6.j])
for i in myarray:
    print(i.real)
    print(i.imag)

def fib(num):
    if num<=1:
        return num
    else:
        return (fib(num-1)+fib(num-2))
for i in range(0):
    print(fib(i))

import numpy

arr=numpy.array([[6,1,2],[3,5,4],[8,9,7]])
print(arr)
print(numpy.ndim(arr))
arr=arr.flatten()
print(arr)
import numpy
arr=numpy.array([[6,1,2],[3,5,4],[8,9,7]])
for x in numpy.nditer(arr):
    print(x)
x=lambda x:x*x
print(x(10))


mystring="shahid"
for i in range(len(mystring)):
    if mystring[i]=='a' or mystring[i]=='e' or mystring[i]=='i' or mystring[i]=='o' or mystring[i]=='u' :
        count=count+1
    else:
        pass
print(count)
mylist=[1,2,3,4,5,3,4,6]
new_list=[]
mylist.sort()
for i in mylist:
    if i in new_list:
        pass
    else:
         new_list.append(i)
print(new_list)
import numpy as np
myarray=np.arange(2,11)
x=myarray[0]
myarray[0]=myarray[len(myarray)-1]
myarray[len(myarray)-1]=x
print(myarray)
from numpy import *
arr=array([[1,2,3],[4,5,6]])
for i in range(2):
    for j in range(3):
        if i==0 and j==0:
            pass
        else:
            print(arr[i][j])

from numpy import *
import numpy
arr=array([1,2,3,4,5,6,4,3,1])
arr2=array([3,4,5,6,7,8])
arr3=numpy.intersect1d(arr,arr2)
print(numpy.unique(arr))

import numpy as np
arr=np.array([[1,3,2],[6,5,4]])
arr.sort(axis=1)
print(arr)'''
#Match,Search,Findall,Sub(r),Split(,)
import re
myname="acc"
Pattern='^ab?'
x=re.search(Pattern,myname)
if x:
    print("yes")

#   'ab?'                :-> has a and folowed by 1 or more b
#   '^a(b*)$'            :->has a followed by 0 or more b
#   'ab{3}?'             :->has a followed by 3 b's
#   'ab+?'               :-> has a followed  by 1 or 0 b 
#   'ab{2,3}'            :->has a followed by 2 to 3 b's
#   '^[a-z]+_[a-z]+$'    :->sequences of lowercase letters joined with a underscore.
#   '[A-Z]+[a-z]+$'      :->sequences of one upper case letter followed by lower case letters
#   '\w+\S*$'            :->
#   '\w*z.\w*'           :->
#   '\Bz\B'              :->word containing 'z', not at the start or end of the word.
#   '^[a-zA-Z0-9_]*$'    :->sequence of characters
#   re.compile(r"^5")    :->string will start with a specific number.
