from collections import Counter
mylist=[2,2,3,2,4,3,3,3,5,6,5,6,7,7,7,7]
#To get the number of repitition of an element
print(Counter(mylist))
ele=Counter(mylist)
#Get the list of repeated/countered elements
print(list(ele.elements()))
#To get most common elements->returns a tuple
print(ele.most_common())
#to remove repitition of elements
sub={2:1,3:2,7:2}
ele.subtract(sub)
print(ele.most_common())