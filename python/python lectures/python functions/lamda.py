#lamda functions/amonymous/one line function
'''def double(x):
    return 2*x     
result=double(a)'''
#print(result)
#a=int(input("enter no"))  
 
 
  
double=lambda x:x*2
add=lambda x,y:x+y
product=lambda x,y,z:x*y*z
print(double(37))
print(add(5,10))
print(product(2,3,4))

my_list1=[2,5,8,10,9,3]
my_list2=[1,4,7,8,5,1]

a=map(lambda x:x*2,my_list1)  #using map fn to double elements
print(list(a))

b=map(lambda x,y:x+y,my_list1,my_list2)  #adding two lists
print(list(b))
#using filter function----->>>>

c=filter(lambda x:x%2==0,my_list1)
print(list(c))

d=filter(lambda x:True if x>=5 else False,my_list1)
print(list(d))

#reduce function
from functools import reduce
#sum of all elements in list
e=reduce(lambda x,y:x+y,my_list1)
print(e)

f=filter(lambda x:x*0,my_list1)
print(list(f))
from functools import reduce
g=reduce(lambda x,y:x+y,my_list1)
print(g)

my_score=[2,5,7,8,9,1,2,35,89,10]

h=filter(lambda x:x%5==0,my_score)
print(list(h))

i=reduce(lambda x,y:x+y,my_score)
print(i)

#normal function
def square(x):
    return x*x
#lambda function
f=lambda a:a*a
g=lambda a:a*a*a 
print(f(3))
print(g(3))
print(square(3))

nums=[1,2,3,4,5,6,7,8,9,10]
for i in nums:
    if i%3==0:
        print(i)



