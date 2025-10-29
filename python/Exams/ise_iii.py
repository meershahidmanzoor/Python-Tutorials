#Question Mo.2:->Addition of two arrays:->
from numpy import *
arr1=array([1,2,3,4,5])
arr2=array([6,7,8,9,10])
arr3=arr1+arr2
print("Resultant aray after adding two arays:->")
print(arr3)

#Question No.2:->Array split
arr4=array([1,2,3,4,5,6,7,8,9,10,11,12])
newarr=array_split(arr4,4)
print("Splitted array into four arrays:->")
print(newarr)