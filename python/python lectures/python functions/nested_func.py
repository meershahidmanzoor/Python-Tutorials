'''
def display(a,b,c):
    def show(a,b):
        print(a,b)
    show(a,b)
    print(c)
display("shahid","manzoor","mir")
def mul(a,b,c):
    def mul1(a,b):
        return (a*b)
    mul1(a,b)
    print(mul1(a,b)*c)
mul(2,3,4)

def div(a,b):
    def check(a,b):
        if a<b:
            a,b=b,a
            return(a,b)
    check(a,b)
    print(a,b)
div(10,20)

def add(a,b,c):
    def add1(a,b):
        d=a+b
        return d
    ist=add1(a,b)
    print(ist+c)
result=add(2,3,5)
def even_odd(a,b):
    def check(a):
        if a%2==0:
           print(a)
    check(a)
    if b%2==0:
        print(b)
even_odd(2,5)

def combine(a,b):
   return (a+b)


name=input("enter your name-->>")
fname=input("enter fathers name:->>")
c=combine(name,fname)
print(c)
def greater(x,y):
    if x>y:
        return x
    else:
        return y

def greatest(fun,z):
    if fun>z:
        return fun

    else:
        return z
c=greater(40,20)
d=greatest(c,30)
print(d)

def display_1(x,y,z):
    def show(x,y):
        print(x,end=" ")
        print(y,end=" ")
    show(x,y)
    print(z,end=" ")
name1='shahid'
name2='talib'
name3='manzoor'
display_1(name1,name2,name3)'''




def display(x,y,z):
    def show(p,q):
        print(p,end=" ")
        print(q,end=" ")
    show(x,y)
    print(z)
a='shahid'
b='manzoor'
c='mir'
display(a,b,c)

def add(x,y,z):
    def sum(a,b):
        return (a+b)
    c=sum(x,y)
    print(c+z)
add(10,20,30)



