from numpy import *
#creating two dimmensional array
arr=array([[1,2,3,4,5],[5,7,8,9,10]])
#reshaping an array into different dimensions
arr1=arr.reshape(2,5)
print(arr)

#slicing:->> 2d array
print("Slicing:=>>")
print(arr[0:5,1:5]) 

#itertating:->2d varray
for i in range(2):
    for j in range(5):
        if i==0 and j==0:
            pass
        elif i==1 and j==0:
            pass
        else:
            print(arr[i][j])


#slicing:->> 2d array
myarr=array([6,4,8,1,4])
print("2d slicing:->")
print(myarr[1:4])


#searching an element from an array
newarr=array([1,2,3,4,5,6,4,7,4])
x=where(newarr==4)
print(x)


#joining two arays
arr2=array([3,5,7,9])
arr3=concatenate((newarr,arr2))
print(arr3)


#spliting an aray into parts
arr4=array_split(newarr,3)
print(arr4)


#filtering an array:->>>
nums=array([10,15,30,35,25,20])
x=[True,False,True,True,False,True]
new_nums=nums[x]
print(array(new_nums))


#creating own filter:->>>>>>
val=array([10,20,15,25,5,45])
x=[]
for i in val:
    if i<30 and i>10:
        x.append(True)
    else:
        x.append(False)
new_val=val[x]
print(new_val)

#2.....
mynums=array([2,3,6,7,8,19,10])
filt=[]
for i in mynums:
    if i%2==0:
        filt.append(True)
    else:
        filt.append(False)
newmynums=mynums[filt]
print(newmynums)

#3......direct filter
nums1=array([1,2,3,4,5,6])
filtr_arr=nums1%2==0
newnums=nums1[filtr_arr]
print(newnums)

#searching even elements of a array
z=where(nums1%2==0)
print(z)