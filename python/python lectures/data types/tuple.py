nums=(1,2,3,4,5)
print(nums)
print(nums[0])  #accessing elements of nums
print(len(nums))  #length of nums
print(nums*3)   #repetition of nums
print(3 in nums)  #checking membership of an element in a nums
for i in nums:  #iteration of nums using for loop
    print(i)
print(max(nums))  #largest element in nums
print(min(nums))   #smallest element in nums
nums1=(40,)
nums2=(5,6,7,8,9)
nums3=nums1+nums2   #concatination of two numss to create new nums
nums4=nums+nums1
print(nums3)
print(nums4)
print(nums4[3])   #accessing elements of nums4

names=('shahid','manzoor','mir')
print(names[0])
print(names[1:])  #slicing in names
for i in names:
    print(i)
names1=('talib','manzoor','mir')
names2=names+names1
print(names2)
print('shahid' in names2)

a=[1,2,3,4,5]
print(tuple(a))  #conversion of list into tuple
del(a)
print(a)  #deleting a tuple


