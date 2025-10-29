'''class student:
    def add(self,a=None,b=None,c=None):
        s=0
        if a!=None and b!=None and c!=None:
            s=a+b+c
        elif a!=None and b!=None:
            s=a+b
        else:
            s=a
        return s
obj1=student()
print(obj1.add(10))


class area:
    def calculate(self, a=None, b=None, c=None):
        res=1
        if a != None and b == None and c==None:
            res = 3.14*a*a
        elif a!=None and b!=None and c==None:
            res=a*b
        else:
            res=0.5*a*b
        return res


polygon= area()
print(polygon.calculate(2,3,1))

class calc:
    def display(self,a=None,b=None,c=None):
        if a!=None and b!=None and c==None:
            return a+b
        else:
            return a+b+c
obj=calc()
print(obj.display(10,20,30))
print(obj.display(10,20))'''