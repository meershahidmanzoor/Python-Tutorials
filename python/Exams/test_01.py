class student:
    def __init__(self,roll):
        self.roll=roll
class test(student):
    def __init__(self, roll,marks1,marks2):
        super().__init__(roll)
        self.marks1=marks1
        self.marks2=marks2
class result(test):
    def __init__(self, roll, marks1,marks2):
        super().__init__(roll, marks1,marks2)
    def display(self):
        print("-------FINAL RESULT---------")
        print("Roll no. a of student=",self.roll)
        print("Marks obtsained in Python=",self.marks1)
        print("Marks obtained in DMS=",self.marks2)
        total=self.marks1+self.marks2
        print("Total marks obtained=",total,"out of 200")
        print("Percentage=",float((total)/200)*100)
        if self.marks1>=40 and self.marks2>=40:
            if total>=180 and total<=200:
              print("Grade=A+")
            elif total>=150 and total<180:
              print("Grade=A")
            elif total>=100 and total<150:
              print("Grade=B")
            elif total>=80 and total<100:
              print("Grade=C")
        else:
            print("Failed to qualify")
a=int(input("Enter your roll number:->"))
b=int(input("Enter the marks obtained in Python(out of 100):->"))
c=int(input("Enter  the marks  obtained in  DMS(out of 100):->"))
stu=result(a,b,c)
stu.display()
