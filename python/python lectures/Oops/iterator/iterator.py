'''nums=[1,2,3,4,5]
print(nums[2])  #---getting elements of list using indices 
for i in nums:  #---getting elements of list using for loop
    print(i)

it=iter(nums)  #----creating iterator using name and 'iter'
print(it.__next__())   #-------next(in-built function gives next value or item)
print(it.__next__())
print(next(it))
class topten:
    def __init__(self):
        self.num=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.num<=10:
            val=self.num
            self.num=self.num+1
            return val
        else:
            raise StopIteration
                        
        
values=topten()
for i in values:
    print(i)
#creating own iterator---->we need to use iter & next -inbuilt methods,own class and its object
class numbers:
    def __iter__(self):
        self.num=1
        return self
    def __next__(self):
        if(self.num<=10):
            val=self.num
            self.num=self.num+1
            return val
        else:
            raise StopIteration
obj=numbers()
for i in obj:
    print(i)'''

'''class values:
    def __iter__(self):   #act for intialise the first value
        self.first=2
        return self
    def __next__(self): #----next function will act like for loop
        if(self.first<=10):
            value=self.first
            self.first+=2
            return value
        else:
            raise StopIteration
val=values()  #------(2,4,6,8)---container for objects getting returned
for i in val:
    print(i)


class calculate:
    def __iter__(self):
        self.num = 0
        return self

    def __next__(self):
        if self.num <= 60:
            value = self.num
            self.num = self.num+6
            return value
        else:
            raise StopIteration


values = calculate()
for i in values:
    print(i)'''

'''nums=[2,3,4,5,6,7,8]

print(nums[1])    
for i in nums:
    print(i)

obj=iter(nums)
print(obj.__next__())
print(obj.__next__())
print(obj.__next__())
for i in obj:
    print(i)
class display:
    def __iter__(self):
        self.num=10
        return self
    def __next__(self):
        while self.num<=100:
            val=self.num
            self.num=self.num+1
            return val
        else:
            raise StopIteration
values=display()
for i in values:
    print(i)
nums=[1,2,3,4,5]
it=iter(nums)
print(it.__next__())
for i in nums:
    print(i)'''
class calc:
    def __iter__(self):
        self.num=2
        return self
    def __next__(self):
        if self.num<=20:
            value=self.num
            self.num=self.num+1
            return value
        else:
            raise StopIteration

obj=calc()
for i in obj:
    print(i)


