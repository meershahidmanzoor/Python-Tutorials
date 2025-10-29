#passing object of one class to another class:->>>>>>>>
'''class editor1:
    def execute(self):
        print("compiles,executes,shows result")


class editor2:
    def execute(self):
        print("checks spelling,formatting,compiles,executes,shows result")

ide=editor1()
class code:
    def display(self,ide):
        ide.execute()
       
obj1=code()
obj1.display(ide)
class codeblocks:
    def display(self):
        print("easy to use")
        print("slow execution")
        print("late output")
        print("compiles")
        print("execution")
ide=codeblocks()
class vscode:
    def display(self):
        print("easy to use")
        print("fast execution")
        print("quick output")
        print("compiles")
        print("execution")
ide1=vscode()
class laptop:
    def show(self,ide1):
        ide1.display()
obj1=laptop()
obj1.show(ide1)
class student:
    def display(self):
        print("shahid")
        print("btec-cse")
        print("kashmir")
obj=student()
class info:
    def show(self,obj):
        obj.display()
obj1=info()
obj1.show(obj)



class employee:
    def __init__(self):
        self.name='shahid'
        self.company='google'
        self.age=20
    def display(self):
        print(self.name,self.company,self.age)
emp=employee()
class info:
    def display(self,emp):
        emp.display()
obj=info()
obj.display(emp)'''

