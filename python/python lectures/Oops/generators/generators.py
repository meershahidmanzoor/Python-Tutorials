'''def top10():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5
    yield 6
values=top10()
print(values.__next__())
for i in values:
    print(i)'''

'''def nums():
    yield 10
    yield 20
    yield 30
    yield 40
values=nums()
print(values.__next__())
for i in values:
    print(i)
def square():
    num=1
    while num<=10:
        sq=num*num
        yield sq
        num=num+1
values=square()
for i in values:
    print(i)

def calculate():
    num=1
    while num<=10:
        if num%2==0:
            yield num
        num=num+1
values=calculate()
for i in values:
    print(i)'''

'''def find():
    n=1
    while n<=20:
        yield n
        n=n+1
values=find()
for i in values:
    print(i)'''

'''def display():
    n=3
    while n<=20:
        yield n
        n=n+1
val=display()
for i in val:
    print(i)
def loop():
    n=10
    while n<=100:
        yield n
        n=n+10
a=loop()
print(a.__next__())
for i in a:
    print(i)'''


def odd():
    num=20
    while num<=50:
        if num%2!=0:
            yield num
        num=num+1
values=odd()
for i in values:
    print(i)

       