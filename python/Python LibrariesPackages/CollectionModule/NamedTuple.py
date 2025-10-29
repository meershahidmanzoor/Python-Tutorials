from collections import namedtuple
#first specify tuple name
#then element name
#then elements' property
x=namedtuple('Courses','name,language')
t=x('ML','python')
print(t)

y=namedtuple('students','name,rollno')
z=y('Shahid','44')
print(z)

tup=namedtuple('Teachers','Name,Subject')
myteachers=tup('Metagar','python')
print(myteachers)

#Make list as named tuple:->
mylist=['Dol','DMS']
print(tup._make(mylist))
#Namedtuple into dictinary:->
print(myteachers._asdict())
