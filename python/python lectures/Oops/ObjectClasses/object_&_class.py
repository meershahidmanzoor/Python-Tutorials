'''class dispalay:  #declaring class
    def show():   #declaring method inside class
        print("Shahid Manzoor")  #printing data inside method
play=dispalay()  #decleration of an object of declared class
print(type(play))   #printing type of object
dispalay.show()


class calculate:
    def check(a):
        if a%2==0:
            print("even")
        else:
            print("odd")
a=23
obj=calculate()
print(type(obj))
calculate.check(a)


class calc:
    def show(a,b):
        print(a,b)
p=calc()
print(type(p))
calc.show(20,10)'''

class check:
    def show(a):
       print("hello user!")

obj=check()
obj.show()
