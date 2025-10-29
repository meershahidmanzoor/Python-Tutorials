'''def great(x):
    if x>10:
        print(x)

a=10
great(a)

def password(str):
    if str=='shahid':
        print("file opened")

passw=input()
password(passw)
def even(i):
        return i%2==0
nums=[1,2,3,4,5,6,7,8,9,10]
evens=list(filter(even,nums))
print(evens)'''

nums=[1,2,3,4,5,6,7,8,9,10]
evens=filter(lambda x:x%2==0,nums)
print(list(evens))
s=filter(lambda x:x>5 ,nums)
print(list(s))
