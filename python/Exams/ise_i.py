#QUESTION NO.1:-> PERFECT NUMBER
'''def perfect(a):
    fact=[]
    for i in range(1,a+1):
        if a%i==0:
            print(i)
            fact.append(i)
    sum=0
    length=len(fact)
    print(length)
    for j in range(0,length-1):
        sum=sum+fact[j]
    print("ist sum=",sum)
    sum1=0
    for k in range(0,length):
        sum1=sum1+fact[k]
    print("2nd sum=",sum1)
    if sum==a and sum1/2==a:
        print("perfect number")
    else:
        print("not perfect number")
num=int(input("enter any number:->"))
perfect(num)'''
#QUESTION NO.2:->STRING (ING,LY)
string=input("enter any string:->")
str1=string[-3:]
if len(string)<3:
    print(string)
elif str1=='ing':
    print(string+'ly')
else:
    print(string+"ing")

