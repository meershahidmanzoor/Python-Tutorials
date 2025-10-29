mydic={1:'shahid',2:'sahil',3:'umar',4:'waseem'}
urdic=mydic.copy()
print(urdic)
keys=(1,2,3,4)

#form dic with diff.keys but same values
values='shahid'
mydic2=dict.fromkeys(keys,values)
print(mydic2)

print(mydic.items())
print(mydic.keys())
print(mydic.values())

#to remove specified key value
print(mydic.pop(1))

#to remove one random value & key
print(mydic.popitem())
print(mydic.popitem())
print(mydic.popitem())

mydic3={1:'white',2:'red',3:'orane'}
#add new items(key+value) to dic
print(mydic3.update({4:'green'}))
print(mydic3)

#to get value of key if present.if not pass the value 
print(mydic3.setdefault(5,"black"))
