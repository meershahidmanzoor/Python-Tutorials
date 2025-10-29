'''class A: #parent class
    def feature1(self):
        print("feature 1 is working")
    def feature2(self):
        print("feature 2 is working")
class B(A): #child/sub-class of A
    def feature3(self):
        print("feature 3 is working")
    def feature4(self):
        print("feature 4 is working")
class C(B): #Multi-level inheritance
    def feature5(self):
       print("feature 5 is working")
a=A()
b=B()
c=C()
c.feature1()
c.feature2()
c.feature3()
c.feature4()
c.feature5()
#----------multiple inheritance
class A:
    def feature1(self):
        print("feature 1 is working")
    def feature2(self):
        print("feature 2 is working")
class B: 
    def feature3(self):
        print("feature 3 is working")
    def feature4(self):
        print("feature 4 is working")
class C(A,B): #multiple class
    def feature5(self):
       print("feature 5 is working")
obj=C()
obj.feature1()
obj.feature2()
obj.feature3()
obj.feature4()
obj.feature5()


#single level
class parent:
    def info1(self):
        print("karan sharma")
class child(parent):
    def info2(self):
        print("sourabh sharma")
obj=child()
obj.info1()
obj.info2()

#multiple

class parent1:
    def info1(self):
        print("kumar ")
class parent2:
    def info2(self):
        print("kiran")
class child(parent1,parent2):
    def info3(self):
        print("vivek")
obj=child()
obj.info1()
obj.info2()
obj.info3()

#multi-level
class computer:
    def config1(self):
        print("base model")
        print("different types")
class laptop(computer):
    def config2(self):
        print("portable")
        print("costly")
class desktop(laptop):
    def config3(self):
        print("not portable")
        print("low cost")
obj=desktop()
obj.config1()
obj.config2()
obj.config3()



class vehicle:
    def display1(self,x,y,z):
        print("Name=",x)
        print("Model=",y)
        print("Price=",z)
class car(vehicle): 
    def display2(self,x,y,z):
        print("====car====")
        print("Name=",x)
        print("Model=",y)
        print("Price=",z)
class bus(car):
     def display3(self,x,y,z):
        print("====Bus====")
        print("Name=",x)
        print("Model=",y)
        print("Price=",z)
class bike(bus):
     def display4(self,x,y,z):
        print("====Bike====")
        print("Name=",x)
        print("Model=",y)
        print("Price=",z)
obj=bike()  #commmon object for all the classes
obj.display1("General vehicles","multiple models","different prices")
obj.display2("BMW","2007","50 Lakh")
obj.display3("Bus","2010","15 Lakh")
obj.display4("Enfield","2020","1.5 Lakh")'''

