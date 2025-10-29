'''print(sum(nums))
sum=1
for i in nums:
    sum=sum*i
print(sum)
nums.sort()
print(nums[4])
nums=[44,67,12,90,32,11,6]
#count of elements in list
c=0
for i in nums:
    c=c+1
print(c)
nums.sort()   #sorting list
print(nums[c-1])  #largest no in list
print(nums[0])  #smallest element from list
#find the larger element from array/list
l=0
for j in nums:
        if j>l:
            l=j
print(l)
#find te smallest no.from list/array  
s=nums[0]
for j in nums:
    if j<s:
        s=j
print(s)
#count the no of strings from list with ist & 2nd word same
names=['aba','abc','121','ssd','sas']
c=0
for i in names:
    if i[0]==i[-1]:
        c=c+1
print(c)'''
#sortinf a list---->>>
nums=[]
n=int(input("enter the no of elements for list"))
print("enter the elements of list")
for i in range(5):
    x=int(input())
    nums.append(x)
for i in range(n):
    for j in range(i+1,n):
        if nums[i]>nums[j]:
            temp=nums[i]
            nums[i]=nums[j]
            nums[j]=temp
for i in range(5):
    print(nums[i])