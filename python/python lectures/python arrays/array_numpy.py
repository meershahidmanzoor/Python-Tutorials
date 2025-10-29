from numpy import *
import numpy
arr=ones(5,int)       
print(arr)
arr=array([1,2,3,4,5])   
arr=arr+5          #adding 5 to eacxh element of an array
print(arr)
arr1=array([1,2,3,4,5])
arr2=array([1,2,3,4,5])
arr3=arr1+arr2     #adding two arrays arr1 & arr2
print(arr3)
arr=array([100,1000,50,1200,400],int)
print(sqrt(arr))    #square root of an array
print(sum(arr))     #sumn of an array
print(sin(arr))     #sin value of an array elements
print(cos(arr))     #cos value of an array elements
print(log(arr))     #log value of an array elements
print(arr.dtype)    #data type of an array 
print(min(arr))     #minimum value of an arary
print(max(arr))     #max value of an array
print(sort(arr))    #sorting an array
arr1=array([1,2,3,4,5],int)
arr2=array([1,2,3,4,5],int)
print(concatenate([arr1,arr2])) #concatination of two arrays
arr3=arr1      #copying one array to another
print(arr3)   #printing new address
print(id(arr1))    #both will have same address
print(id(arr3))
arr3=arr1.view()#copying an arr1 to arr3 with diff. memory location
arr1[1]=0   #it will effect both the arrays
print(arr1)
print(arr3)
print(id(arr1))    #now both will have diff.address(shallow copy)
print(id(arr3))
arr1=array([1,2,3,4,5])
arr2=arr1.copy() #deep copy
arr1[2]=10  #it will not affect the 2nd array
print(arr1)
print(arr2)
print(id(arr1))  #address will also be different
print(id(arr2))

'''#display table of a given no using python
num=int(input("enter any number"))
for i in range(1,11):
        result=num*i
        print(num,"*",i,"=",result)
        print()'''

arr4=array([1,2,3,4,5,6])
arr5=array([2,3,4,5,5])

print(intersect1d(arr4,arr5)) #intersection of two arrays

print(unique(arr5))  #remove repitition

print(union1d(arr4,arr5))  #prints union of two arrays

arr6=arr4.reshape(2,3)
print(arr6)


arr4=arr4.astype('float64')
print(arr4)
        