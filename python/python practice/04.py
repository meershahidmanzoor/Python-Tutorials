nums=(1,2,5,7,10)
print(nums.count(7))
try:
    print(nums.index(6))
except Exception as e:
    print("error!")
print(nums[0])
print(nums*2)
print(10 in nums)
print(nums[2:])

