import json
#To covert json into python
x =  '{ "name":"John", "age":30, "city":"New York","Salary":false}'
y=json.loads(x)
print(y)

#To covert Python into Json
x =  { "name":"John", "age":30, "city":"New York","Salary":False}
y=json.dumps(x)
print(y)