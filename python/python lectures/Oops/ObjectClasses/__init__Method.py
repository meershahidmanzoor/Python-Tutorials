'''class display:
    def __init__(self,cpu,ram):
        self.cpu=cpu
        self.ram=ram
        
    def show(self):
        print("configuration is:",self.cpu,self.ram)
        
obj1=display('core i5','16 gb')
obj2=display('core i3','8 gb')
obj1.show()
obj2.show()

class show:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def display(self):
        print(self.a,self.b)
obj1=show(10,20)
obj2=show(30,40)
obj1.display()
obj2.display()


class name:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def display(self):
        print(self.a,self.b)


obj1=name('shahid','manzoor')
obj2=name('talib','manzoor')
obj1.display()
obj2.display()
class sum:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def calc(self):
        print(self.a+self.b)


obj=sum(10,20)
obj1=sum(100,200)
obj.calc()
obj1.calc()
class computer:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def display(self):
        print("configuration is:",self.a,self.b)

comp1=computer('Hp','i5')
comp2=computer('ios','i7')
comp1.display()
comp2.display()


class myclass:
    def __init__(self,a,b):
        self.a=a
        self.b=b
obj=myclass(44,'shahid')
print(obj.a)
print(obj.b)


class check:
    def __init__(self,a):
        self.a=a
    def re_check(self):
        for i in range(2,self.a-1):
            if self.a%i==0:
                print("not prime")
                break
        else:
            print("prime")
num=int(input("enter number->"))
obj=check(num)
obj.re_check()


class myclass:
    def __init__(self,name,roll,div,stream):
        self.name=name
        self.roll=roll
        self.div=div
        self.stream=stream
    def display(self):
        print(self.name,self.roll,self.div,self.stream)
obj=myclass('sybtech',64,'B','CSE')
obj.display()


class check:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def div(self):
        if self.a>self.b:
            print(self.a/self.b)
        else:
            print(self.b/self.a)
obj=check(20,10)
obj.div()'''



        
