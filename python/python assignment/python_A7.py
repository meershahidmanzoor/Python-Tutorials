'''#program no->01
a=int(input("enter ist number:->"))
b=int(input("enter 2nd number:->"))
try:
    print(a/b)
except ZeroDivisionError:
    print("please check your dividend")
finally:
    print("process completed")
#program no->02
try:
    a=int(input("enter any number:->"))
    if a%2==0:
        print("even")
    else:
        print("odd")
except Exception:
    print("please check your input")
finally:
    print("process completed")
#program no:03
dictionary={1:'python',2:'java',3:'c#',4:'php',5:'cpp'}
print(dictionary)
try:
    print("operation started")
    key=int(input("enter the key only in terms of integers"))
    print(dictionary.get(key))    
except ValueError as e:
    print("invalid value")
finally:
    print("operation closed")

#file handling------->
f=open("python\python ass\Mydata.txt",'r')
print(f.read())

f1=open("python\python ass\Mydata.txt",'r')
#print(f1.read())
for i in f1:
    print(i.upper())

f2=open("python\python ass\Mydata.txt",'a')
f2.write("\nnew data written")

f2=open("python\python ass\Mydata.txt",'r')
print(f2.read())'''

