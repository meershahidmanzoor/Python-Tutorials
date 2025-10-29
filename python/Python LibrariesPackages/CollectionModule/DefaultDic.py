from collections import defaultdict
mydict={1:'A',2:'B',3:'C',4:'D',5:'E'}
print(mydict[5])

#When keyError occurs-->>use default dict
mydict1=defaultdict(int)
mydict1[1]='A'
mydict1[2]='B'
mydict1[3]='C'
print(mydict1)
print(mydict1[4])#--->key outta range will not throw error-->retur Zero