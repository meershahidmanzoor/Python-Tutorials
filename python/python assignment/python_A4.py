#1.factorial of an no using function:->
def fact(x):
    i=1
    sum=1
    while i<=x:
       sum=sum*i
       i=i+1
    return sum
       

x=int(input("enter any number------>"))
factorial=fact(x)
print("factorial of",x,"is=",factorial)

#2.display fibonacci series using function
a=int(input("enter the number of terms--->"))
x1=0
x2=1
print(x1,end=" ")
print(x2,end=" ")
i=2
while i<=a:
    x3=x1+x2
    print(x3,end=" ")
    i=i+1
    x1=x2
    x2=x3


print("\n") 
#3.to get the ist 2 and last 2 elements of string:>>
string=input("enter any string--->")
while len(string)>2:
    print(string[:2])
    print(string[-2:])
    break

    