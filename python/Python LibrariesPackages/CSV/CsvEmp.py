import csv
with open('Emp.csv','w') as file:
    file_writer=csv.writer(file)
    stunum=int(input("Enter the number of sEmployees:->:->"))
    head=int(input("Enter the  Number of Columns/Heads:->"))
    headlist=[]
    for i in range(1,head+1):
        if i==1:
            x=input(f"Enter {i}st head:->")
            headlist.append(x)
        elif i==2:
            x=input(f"Enter {i}nd head:->")
            headlist.append(x)
        elif i==3:
            x=input(f"Enter {i}rd head:->")
            headlist.append(x)
        else:
            x=input(f"Enter {i}th head:->")
            headlist.append(x)   
    file_writer.writerow(headlist)
    info_list=[]
    for j in range(stunum):
        info_list.clear()
        for k in headlist:
            z=input(f"Enter {k}:->")
            info_list.append(z)
        file_writer.writerow(info_list)
        



    