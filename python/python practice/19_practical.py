from random import randint
from numpy import *
arr1=array([1,2,3,4,5])
#Deep copy
arr2=arr1.copy()
print(arr2)
#shallow Copy
arr3=arr2.view()
print(arr3)
print(arr2)

#inner,outer,cross product:->
myarr1=array([[1,2],[3,4]])
myarr2=array([[1,2],[3,4]])
mymatrix1=matrix(myarr1)
mymatrix2=matrix(myarr2)
print(mymatrix1)
print(mymatrix2)
mymatrix3=mymatrix1*mymatrix2
print("Cross Product of two Matrices:->")
print(mymatrix3)

print("Outer product:->")
print(outer(mymatrix1,mymatrix2))

print("Inner product:->")
print(inner(mymatrix1,mymatrix2))

#power of array elements:->
nums=array([2,4,6,8])
print(pow(nums,2))

#check whether two random arrays come out to be equal:->
r1=random.randint(1,100,5)
print(r1)
r2=random.randint(1,100,5)
print(r2)
comp=r1==r2
equalarray=comp.all()
if equalarray:
    print("Equal")
else:
    print("Not Equal")

#Round off upto given decimal number
mynums=array([1.5654,2.6132,7.3987,8.4275])
print(around(mynums,2))

#maximum frequency of an element in an array:->
rolllist=array([1,2,3,2,4,2,3,5,6,7,8,3,3])
freq=bincount(rolllist).argmax()
print(freq)
