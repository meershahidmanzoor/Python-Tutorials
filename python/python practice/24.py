import numpy as np
arr1=np.array([0,1,1,0,1],bool)
arr1=arr1.astype(complex)
print(arr1)

arr2=np.array([[1,2,3],[4,5,6]])
for i in np.nditer(arr2):
    print(i)
arr3=np.array([1,2,3,4,5])
x=np.where (arr3%2==0)
print(x)

mynames=['shahid','baban','ruturaj']
mynames.sort()
print(mynames)

arr4=np.array([1,2,3])
arr5=np.array([5,6,7])
arr6=np.concatenate((arr4,arr5))
print(arr6)
arr7=[False,True,False]
arr8=arr4[arr7]
print(arr8)

nums=np.array([1,2,3,4,5,6])
filter_array=[]
for i in nums:
    if i %2!=0:
        filter_array.append(True)
    else:
        filter_array.append(False)

x=nums[filter_array]
print(x)