from  numpy import *
#decleration of 2d and multidimensional arrays
arr=array([
           [1,2,3,4,5,6],
           [5,6,7,8,9,5]
        ])
print(arr.dtype)   #gives the datatype of array
print(arr.ndim)    #dimmensions of array
print(arr.shape)   #gives us the no.of rows & columns 
print(arr.size)    #total no.of elements
print(arr)

arr1=arr.flatten()    #multi-D array into one-d array
print(arr1)

arr2=arr.reshape(4,3)   #1-D array into multi-D arrray
arr3=arr.reshape(2,6)
print(arr3)
print(arr2)

nums=array([
        [1,2,3],
        [4,5,6],
        [7,8,9]
        ])
nums2=nums.reshape(3,1,3)    #again creating 3-D array
print(nums2)

#Slicing----->>>indexing------>>>>>
print(nums2[0,0,0])  #Slicing in 3d
print(nums[0,1])     #Slicing in 2d

