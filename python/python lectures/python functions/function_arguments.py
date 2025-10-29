#different ways of passing arguments to funtions:->
def vote(x):
    if x>=18:
        print("yes")
    else:
        print("no")

age=int(input("enter your age"))
vote(age)
def add(*b):
    a=0
    for i in b:   
        a=a+i
    print(a)

add(10,20,30,40,50)

def sum(*a): #variable length argument
    c=0
    for i in a:
        c=c+i
    print(c)
sum(1,2,3,4,5,6,7,8,9,10)
def display(x,y=18):    #default keyword
    print(x)
    print(y)
display(10)

def display(x,y=18):    #default keyword
    print(x)
    print(y)
display(10,30)  #this time default will get updated'''
#if we want to pass multiple data--->>>
def info(name,*b):
    print(name)
    print(*b)
info('shahid',44,'sybtech',7006843435)

#passing multiple data to function-->>>
def info(*b):
    print(*b)
info('shahid',44,'sybtech',7006843435)

#passing and printing different data with keys to function--->>``
def info(**b):
    print(b)
info(name='shahid',age=44,year='sybtech',mob=7006843435)

#printing data keywise separately--->>>
def info(**b):
    for i,j in b.items():
        print(i,j)
    
info(name='shahid',age=44,year='sybtech',mob=7006843435)