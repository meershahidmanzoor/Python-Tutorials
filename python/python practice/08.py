nums=[]
n=int(input("Enter number of items:->"))
for i in range(n):
    x=int(input("Enter an element:->"))
    nums.append(x)
print(nums)
nums2=[]
y=int(input("Enter the item upto which yu wanna reverse:->"))
for i in nums:
    nums2.append(i)
    if i==y:
        z=nums.index(i)
        break
print(nums2)
nums2.reverse()
j=z+1
while j<len(nums):
    nums2.append(nums[j])
    j=j+1
print(nums2)



