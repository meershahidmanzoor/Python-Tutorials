import pandas as pd 
from sklearn.datasets import load_iris
iris=load_iris()
iris.data
iris.feature_names
iris.target_names
x=iris.data#data stored in x
y=iris.target#no.of flowers in each category
df1=pd.DataFrame(x,columns=iris.feature_names)
df2=pd.DataFrame(y,columns=['Output'])
df3=pd.concat([df1,df2],axis=1)
from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=21)
from sklearn.neighbors import KNeighborsClassifier
knn_classifier=KNeighborsClassifier(n_neighbors=1)
knn_classifier.fit(X_train,y_train) # Training the KNN classifier
y_pred=knn_classifier.predict(X_test) #Predicting output by the KNN classifier
print("Predicted class of Flower is:",iris.target_names[y_pred[29]])
from sklearn.metrics import accuracy_score
print("Training Accuracy:", accuracy_score(y_train,knn_classifier.predict(X_train)))
print("Testing Accuracy:", accuracy_score(y_test,y_pred))