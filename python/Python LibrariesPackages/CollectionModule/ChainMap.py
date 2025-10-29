from collections import ChainMap
dict1={1:'value1',2:'value2'}
dict2={3:'value3',4:'value4'}
dict3=ChainMap(dict1,dict2)#Merge two dictionaries
print(list(dict3)) #Get only keys