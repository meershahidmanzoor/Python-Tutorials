import pandas as pd
dataset=pd.read_csv('python\python practice\Salary_Data.csv')
x=dataset.iloc[:,0:-1].values#0 to 2nd last->input column
y=dataset.iloc[:,-1].values# last only->output column
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size = 0.3, random_state = 41)
from sklearn.linear_model import LinearRegression
regressor = LinearRegression() # Create object of regression model
regressor.fit(X_train, y_train) # train the regression model
y_pred = regressor.predict(X_test)# Predicting the Test set results
print(dataset.target_names[y_pred[5]])