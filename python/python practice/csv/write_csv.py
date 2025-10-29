import csv
with open("python\Python LibrariesPackages\CSV\Address.csv",'r') as read_csv:
    csv_read=csv.reader(read_csv)
    with open("Sybtech.csv",'w') as new_file:
        csv_write=csv.writer(new_file)
        for i in csv_read:
            csv_write.writerows(i)
