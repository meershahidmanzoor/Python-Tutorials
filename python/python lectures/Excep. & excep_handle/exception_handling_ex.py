nums=[]
try:
    print("process started")
    n=int(input("enter the number of elements"))
    for i in range(n):
        x=int(input("enter the next number:"))
        nums.append(x)
    a=int(input("enter the index from which you want to get the element"))
    print(nums[a])
except Exception as e:
    print("wrong input entered")
finally:
    print("process completed")



dictionary={1:'python',2:'java',3:'c#',4:'php',5:'cpp'}
print(dictionary)
try:
    print("operation started")
    key=int(input("enter the key only in terms of integers"))
    print(dictionary.get(key))    
except ValueError as e:
    print("invalid value")

finally:
    print("operation closed")




