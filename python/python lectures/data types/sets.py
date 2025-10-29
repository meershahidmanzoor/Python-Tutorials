a={1,2,3,4,5}                #declaration of set
print(a)
b={'hello',1,2,3,(4,5,6)}   #set of string,integer & tuple
print(b)
a.add(6)                   #adding single element to a set
print(a)
a.update([7,8,9,10])       #adding multiple elements to a set
print(a)
a.add('shahid')           #adding single string to a set
print(a)
a.update(['manzoor','mir'])  #adding multiple strings to a set
print(a)

a.discard('mir')  #delete a string element from set using discard
print(a)
a.discard(7)      #delete an element from set using discard fn 
print(a)
a.remove(10)       #delete an element from set using remove fn
print(a)
a.remove("shahid")  #delete a string element from set using remove fn
print(a)
print(a.pop())  #pooping a random element from set
print(a.pop())

set1={5,6,7,8,9,10,6}
set2={1,2,3,4,5,6}

print(set1 | set2)    #uninion of two sets using | opertor,repeated elements won't be printed
print(set1 & set2)    #intersection of two sets using & opertor,finds common elements 
print(set1 - set2)    #gives a set with difference of two set elements,using - operator
print(set1 ^ set2)    #gives set of diff. elements not present in both sets ,using ^ operator
set1.clear()          #deleting whole set
print(set1)
set3=set2.copy()      #copying one set to another
print(set3)
set4=set.difference(set2,set3)   #gives difference between two sets
print(set4)
s1={10,20,30,40,60}
s2={50,60,70,10}
s3=s1.difference_update(s2)     #returns none and removes common elements from ist set only
print(s3)
print(s1)
print(s2)

x={1,2,3,4,5}
y={1,2,3,4,5}
z={6,7,8,9,10}
print(x.isdisjoint(y))    #returns false if two sets aren't disjoint
print(x.isdisjoint(z))    #returns true if two sets are disjoint

s={1,2,3,6,7}
p={1,2,3,4,5}
print(s.issubset(p))        #returns true if one set is subset of 2nd set & vice-versa
print(p.issuperset(s))      #returns true if one set is subset of 2nd set & vice-versa
print(s ^ p)
q=s.symmetric_difference(p) #this is same as p^q:gives diff.elemnents from both sets
print(q)
print(s.symmetric_difference_update(p))
print(s)
print(p)
w={'a','b','c','d','e'}
y={'a','b','c','f','g'}
print(w.symmetric_difference_update(y))  #returns none but updates the ist set into the diff.elements from both
print(w)


