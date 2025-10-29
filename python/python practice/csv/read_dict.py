import csv
with open("newfile",'r') as read_csv:
    csv_read=csv.DictReader(read_csv)
    for i in csv_read:
        print(i['name'])