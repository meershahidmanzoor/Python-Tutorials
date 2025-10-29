'''a=10  #global keyword/variable

def display():
    a=20  #local variable
    print("inside function:->",a)
display()



print("outside function:->",a)


#accessing global variable in function
b=20
def show():
    print("local=",b)
show()
print("global=",b)

#changing global variable in function using global keyword
b=20
def show():
    global b
    b=30
    print("local=",b)
show()
print("global=",b)

#changing global variable without effecting local variable:-->>>
b=20
def show():
    b=15
    x=globals()['b']
    print("local=",b)
    globals()['b']=30
show()
print("global=",b)'''

a=10
def view():
    a=20
    print(a)   #same =20
   # x=globals()['a']
    globals()['a']=30
view()
print(a)   #this value =30 now

