from collections import deque
mylist=[1,2,3,4,5]
mylist=deque(mylist)
mylist.appendleft(0)
mylist.append(6)
mylist.extend([7,8])
mylist.extendleft([-1,-2])
print(mylist)
x=mylist.pop()
y=mylist.popleft()
print(x,y)