'''class father:
    def show(self):
        print("samsung j2")
class son(father):
    def show(self):
        print("iphone 11")
obj=son()
obj.show()

class teacher:
    def show(self):
        print("Metagar sir-python")
class student(teacher):
    def show(self):
        print("shahid-btech cse")
s1=student()
s1.show()

#calling base class method (1,2)--ways
class computer:
    def display(self):
        print("geneal computers")
class laptop(computer):
    def display(self):
    #or    computer.display(self) 
        super().display()
        print("laptop-child of computer")
lap=laptop()
lap.display()'''
class student1:
    def show(self):
        print("shahid")
class student2(student1):
    def show(self):
        super().show()
        print("aamir")
obj=student2()
obj.show()

