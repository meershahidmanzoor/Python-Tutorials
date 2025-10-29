nums=[1,2,3,4,5]
size=len(nums)
print(size)
try:
    x=int(input("enter the index of number you want to get:->"))
    print(nums[x])
except Exception:
    print("invalid value!")



