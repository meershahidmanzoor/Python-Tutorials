def check(nums):
    even=0
    odd=0
    for i in nums:
        if i%2==0:
            even=even+1
        else:
            odd=odd+1
    return even,odd  #returning to values---->>>
nums=[]
n=int(input("enter th size of list"))
for i in range(n):
    x=int(input("enter next number"))
    nums.append(x)
print(nums)
even,odd=check(nums)
print(even)
print(odd)
