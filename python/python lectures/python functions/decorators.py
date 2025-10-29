'''def div(a,b):
    print(a/b)
def smart_div(div):
    def check(a,b):
        if a<b:
            a,b=b,a
            return div(a,b)
    return check

div=smart_div(div)
div(4,2)

def display(a,b):
        print(a,b)
def new_display(display):
    def check(a,b):
        if a>b:
            return display(a,b)
    return check
a=30
b=20
display=new_display(display)
display(a,b)

def div(x,y):
    print(x/y)
def new_div(fun,a,b):
    if a<b:  
        return(div(b,a))


new_div(div,5,10)

def div(x,y):
    print(x/y)
def div1(fun,a,b):
    if a<b:
        return(fun(b,a))
    else:
        return(fun(a,b))
div1(div,4,8)
def show(x,y):
    print(x,y)
def show1(fun,a,b):
    if a=='shahid':
        return(fun(a,b))
    else:
        return(fun(b,a))
show1(show,'manzoor','shahid')'''

def display(x,y):
    print(x,y)
def check(fun,a,b):
    if a%2==0:
        return(fun(b,a))
    else:
        return(fun(a,b))

check(display,10,11)







