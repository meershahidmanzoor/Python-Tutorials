import csv
with open('newfile','w') as new_file:
    csv_write=csv.writer(new_file)
    head=[]
    head_num=int(input("Enter the number of heads/colums:"))
    for i in range(head_num):
        x=input("Enter the next head:->")
        head.append(x)
    csv_write.writerow(head)
    emp_num=int(input("Enter the no> of employees:->"))
    for i in range(emp_num):
        info=[]
        info.clear()
        for j in head:
            y=input(f"Enter the {j}")
            info.append(y)
        csv_write.writerow(info)