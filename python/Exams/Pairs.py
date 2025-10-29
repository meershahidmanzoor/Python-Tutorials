# def pairs(k,arr):
#     count=0
#     arr=sorted(arr)
#     for i in range(len(arr)):
#         for j in range(i+1,len(arr)):
#             x=arr[i]-arr[j]
#             if(abs(x)==k):
#                 count+=1
#                 # print(arr[i],arr[j],"--->",abs(x))
#     return count

# myset=[1,2,3,4]
# y=pairs(1,myset)
# print(y)

#             # print("Diff=",)
def pairs(K,A):
    count =0
    setA=set(A)
    for x in A:
        if(x-K) in setA:
            count+=1
    return count
    
myset=[1,2,3,4]
y=pairs(1,myset)
print(y)
