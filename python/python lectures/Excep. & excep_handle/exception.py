#errors
#1.compile time error/syntax error
#2.logical error
#3.run time error
print("enter your data")   
try:
    print("resource opened")
    a=int(input("enter ist number:->"))
    b=int(input("enter 2nd number:->"))
except ValueError as e:
    print("wrong input")
try:   
    print(a/b)     
except Exception as e:
    print("something went wrong!,",e)
try:
    x=int(input("enter any number:->"))
    print(x)  
except ValueError as e:
    print("you aren't giving the right value")
except Exception as e:
    print("something went wrong!")
finally:
    print("resource closed")