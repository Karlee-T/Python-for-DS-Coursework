import pandas as pd
import numpy as np
from pandas import DataFrame
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier



csv_path = Path(__file__).parent / 'data-heart.csv' #this makes the path to the csv file relative to the location of this script
heartData = pd.read_csv(csv_path) #reads the csv file path 
print(heartData.to_string())


#printing the length of the data set
print('Length of heartData:', len(heartData))

#printing the first 5 rows 
print(heartData.head(5))


X = heartData.iloc[:, :-1].values #using -1 to capture the last column as the target variable and all other columns as features
Y = heartData.iloc[:, -1].values #target variable

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, random_state=0, test_size=0.2) #splitting the data into training and testing sets, 80/20

#feature scaling between -1 and 1
scaler_X = StandardScaler() #creating an instance of the StandardScaler class
X_train = scaler_X.fit_transform(X_train) #fitting the scaler to the training data, and only training the X values
X_test = scaler_X.transform(X_test) #transforming the test data using the same scaler fitted to the training data

import math
k = int(math.sqrt(len(Y_test))) #using square root of the length of the test set to determine the number of neighbors to use in KNN
print("Number of neighbours using sqrt: ", k)

classifier = KNeighborsClassifier(n_neighbors=k, p=2, metric='euclidean') #creating an instance of the KNeighborsClassifier class with the number of neighbors determined by the square root of the length of the test set, using Euclidean distance as the metric

classifier.fit(X_train, Y_train) #fitting the classifier to the training data

Y_pred = classifier.predict(X_test)
#print(Y_pred)

classifier.predict(X_test[0].reshape(1, -1)) #predicting the class of the first test sample
print(classifier.predict(X_test[0].reshape(1, -1)))

from sklearn.metrics import confusion_matrix, accuracy_score, f1_score

cmatrix = confusion_matrix(Y_test, Y_pred) #creating a confusion matrix to evaluate the performance of the classifier
print("Confusion Matrix: \n", cmatrix)

accuracy = accuracy_score(Y_test, Y_pred) #calculating the accuracy of the classifier
print("Accuracy: ", accuracy)

f1 = f1_score(Y_test, Y_pred) #calculating the F1 score of the classifier
print("F1 Score: ", f1)