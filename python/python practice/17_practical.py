#array comparison:->>>>
from numpy import *
arr1=array([])
arr2=array([])
num=int(input("Enter the size for both arrays:->"))
print("Enter the elements of ist array:->")
for i in range(num):
    x=int(input("Enter the next element:->"))
    arr1=append(arr1,x)
print("Enter the elements of 2nd array:->")
for j in range(num):
    y=int(input("Enter the next element:->"))
    arr2=append(arr2,y)
print("The two arrays are:->")
print(arr1)
print(arr2)
comp=arr1==arr2
if comp.all():
    print("True")
else:
    print("False")

#Lexsort array:->>>
from numpy import *
fnames=array(['shahid','tahir','aakash'])
lnames=array(['nabi','farooq','kumar'])
x=lexsort((fnames,lnames))
y=lexsort((lnames,fnames))
print(x)
print(y)

#sorting along rows and colums:->>>>
from numpy import *
arr=array([[3,2,5],[6,1,4],[1,7,2]])
print("Originl array:->>")
print(arr)
#axis=0---->it will sort elements column wise
#axis=-1--->>it will sort elements row wise(default axis value)
#axis=1--->>it will sort elements row wise 
arr.sort(axis=-1)
print(arr)

#get specified array value:->>>>
from numpy import *
arr=array([1,2,3,4,5])
x=3
print(arr[3])

#get particular values from array:->>
from numpy import *
arr=array([13,4,6,10,11,15,20,3,5,50])
for i in range(len(arr)):
    if arr[i]>=10:
        print(i,"--->",arr[i])