import csv
with open('python\Python LibrariesPackages\CSV\stuData.csv') as csv_file:
    #converts that list into dictionary:->
    csv_read=csv.DictReader(csv_file)
    for line in csv_read:
        #printing key wise values from csv file
        print(line['casts'])