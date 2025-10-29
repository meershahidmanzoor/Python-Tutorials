import csv
with open("Emp.csv",'r') as csv_file:
    csv_read=csv.reader(csv_file)
    with open("Sybtech.csv",'w') as new_file:
        csv_write=csv.writer(new_file)
        for i in csv_read:
            csv_write.writerow(i)