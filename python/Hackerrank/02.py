records=[]
n1=int(input("Enter no. of students :->"))
n1=int(input("Enter no. of Entries in each record :->"))
for i in range(n1):
    entries=[]
    for i in range(n1):
        x=input("Enter the {}th".format(i))
        entries.append(x)
    records.append(entries)
print(records)
    