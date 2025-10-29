'''def display(*b):
    print(b)
    for i in b:
        print(i)


display(10, 20, 30, 40)


def add(x, y=20):
    print(x+y)


add(10)
add(20, 30)


def show(name, *b):
    print(name)
    for i in b:
        print(i)


show("shahid", 44, "zaloora")

def show(**b):
   for i,j in b.items():
       print(i,j)
show(name="shahid",rno= 44,ro="zaloora")
def square(x):return x*x
print(square(3))
s=lambda x:x%2
print(s(5))
def check(string):
    lsum=0
    usum=0
    for i in string:
        if i.isupper()==True:
            usum=usum+1 
        else:
            lsum=lsum+1
    print(lsum,usum)
string=input("Enter any string:->")
check(string)
print(string.casefold())
def unique(x):
    myset=set({})
    for i in x:
        myset.add(i)
    print(list(myset))



mylist=[1,2,3,4,5]
unique(mylist)
myset={1,2,3}
def check(x):
    if x%2==0:
        print("even")
    else:
        print("odd")
def display(x):
    check(x)
    print(x)
x=10
display(x)
b=20
def show():
    global b
    b=30
    print("local=",b)
show()
print("global=",b)

def display(a,b):
    print(a,b)
def show(fun,a,b):
    fun(a,b)
show(display,10,20)

def calc(a,b):
    print(a+b)
def show(fun,a,b):
    fun(a,b)
show(calc,10,20)
def check(a,b):
    if a>b:
        return a
    else:
        return b
def display(fun,a,b):
    print(fun(a,b))
display(check,10,20)
a=10
def show():
    a=20
    print(a)
    globals()['a']=30
show()
print(a)
def display(a,b,c):
    def show(a,b):
        print(a,b,end=" ")
    show(a,b)
    print(c)
display(10,20,30)
def display(a,b,c):
    def show(a,b):
        print(a,b,end=" ")
    show(a,b)
    print(c)
display("shahid","manzoor","mir")
def sum(a,b):
    return a+b
def add(fun,a,b):
    print(fun(a,b))
add(sum,10,20)
def check(x):
    even=0
    odd=0
    for i in x:
        if i%2==0:
            even=even+1
        else:
            odd=odd+1
    return even,odd

def display(x):
    for i in x:
        print(i)
mylist=[1,2,3,4,5,6]
display(mylist)
print(check(mylist))'''


def div(a, b):
    return a/b
def check(fun,a, b):
    if a > b:
        return fun(a,b)
    else:
        a, b = b, a
        return fun(a,b)
a = 20
b = 50
print(check(div,a,b))
