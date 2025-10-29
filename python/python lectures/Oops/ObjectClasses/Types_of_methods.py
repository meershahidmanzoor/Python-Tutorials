class student:
    school='WIT'   #class variables
    def __init__(self,a,b,c):
       #instance variables
        self.a=a
        self.b=b
        self.c=c
    def display(self): #instance methods
        return (self.a+self.b+self.c)/3
    def get_values(self):   #instance methods
        return self.a,self.b,self.c
    @classmethod       #--------decorator for class method
    def school_name(cls):  #class method
        return cls.school
    @staticmethod      #--------decorator for static method
    def myname(name,roll,residence):
        print(name,roll,residence)
obj1=student(23,25,29)
obj2=student(19,21,23)
print("average marks of student 1:->",obj1.display())
print("average marks of student 2:->",obj2.display())
print("marks of student 1:->",obj1.get_values())
print("marks of student 2:->",obj2.get_values())
print("school name of student 1:->",obj1.school_name())
print("school name of student 2:->",obj2.school_name())
print("school name of student 1&2:->",student.school_name())   #calling class method using class name
student.myname('shahid',44,'zaloora j&k')