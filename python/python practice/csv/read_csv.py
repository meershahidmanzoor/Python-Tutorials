import csv 
with open("python\Python LibrariesPackages\CSV\Address.csv",'r') as csv_file:
    csv_read=csv.reader(csv_file)
    for i in csv_read:
        print(i)