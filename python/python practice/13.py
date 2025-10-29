class num:
    def __iter__(self):
        self.x=1
        return self
    def __next__(self):
        while self.x<=10:
            val=self.x
            self.x+=1
            return val
        else:
            raise StopIteration
obj=num()
for i in obj:
    print(i)

def top():
    x=1
    while x<=10:
        yield x
        x=x+1
c=top()
for i in c:
    print(i)
