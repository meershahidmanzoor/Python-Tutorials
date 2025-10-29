import csv 
with open("Emp.csv",'w') as csv_file:
    csv_write=csv.writer(csv_file)
    num=int(input("Enter number of columns:->"))
    headlist=[]
    for i in range(num):
        x=input("ENter next heading:-.")
        headlist.append(x)
    csv_write.writerow(headlist)
    emp_num=int(input("Enter the no of employees:->"))
    info_list=[]
    for i in range(emp_num):
        info_list.clear()
        for j in headlist:
            x=input(f"Enter {j}")
            info_list.append(x)
        csv_write.writerow(info_list)
    