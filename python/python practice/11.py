nums=[]
n=int(input("Enter no of elements:->"))
for i in range(n):
    x=int(input("Enter next element:->"))
    nums.append(x)
nums.sort()
count=0
for i in nums:
    count=count+1
least=nums[1]-nums[0]
y=nums[1]
z=nums[0]
for i in range(count):
    for j in range(i+1,count):
        if nums[j]-nums[i]<least:
            least=nums[j]-nums[i]
            y=nums[j]
            z=nums[i]


print(z,y)
#print("least difference:->",least)

