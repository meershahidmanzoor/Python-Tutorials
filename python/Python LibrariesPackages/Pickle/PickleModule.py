import pickle
#Dump data into pickle file
data=[1,2,3,4,5]
file='mydata.pkl'
f=open(file,'wb')
pickle.dump(data,f)

#Read data from pickle file
file='mydata.pkl'
f=open(file,'rb')
data=pickle.load(f)
print(data)
