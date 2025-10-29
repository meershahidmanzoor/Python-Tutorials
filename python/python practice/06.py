A={1,2,3,4,5}
print(A)
B={4,5,6,7,8}
print(B)

print(A.issubset(B))
print(A.isdisjoint(B))
print(A.issuperset(B))

print(A.difference(B))
print(B.difference(A))

print(A.intersection(B))
print(B.intersection(A))

print(A.symmetric_difference(B))
print(B.symmetric_difference(A))



A.symmetric_difference_update(B)
print(A)

B.symmetric_difference_update(A)
print(B)


