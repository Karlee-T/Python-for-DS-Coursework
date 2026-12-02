'''The next time you want to run the web app again,
 Activate the virtual environment
 Run the code
streamlit run KNN_ui_wk8.py'''

import pandas as pd
import numpy as np
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier



#UI title
#create a title for the web app
st.title("KNN Classifier for Diabetes Prediction")
diabetes = pd.read_csv ('diabetes.csv')
print(len(diabetes))
st.write(diabetes.head(5)) #using streamlit to display the first 5 rows of the data set


list_no_zero = ['Glucose', 'BloodPressure', 'SkinThickness', 'BMI', 'Insulin']

for column in list_no_zero:
    diabetes[column] = diabetes[column].replace(0, np.nan) #replacing 0 with nan
    mean = int(diabetes[column].mean(skipna=True))
    diabetes[column] = diabetes[column].replace(np.nan, mean) #replacing nan with mean


print(diabetes['BloodPressure'])

#printing the length of the data set
print('Length of dataset:', len(diabetes))

#printing the first 5 rows 
print(diabetes.head(5))


diabetes = diabetes.drop(columns=['DiabetesPedigreeFunction']) #not used as a feature

X = diabetes.iloc[:, :-1].values #using -1 to capture the last column as the target variable and all other columns as features
Y = diabetes.iloc[:, -1].values #target variable

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, random_state=0, test_size=0.2) #splitting the data into training and testing sets, 80/20

#feature scaling between -1 and 1
scaler_X = StandardScaler() #creating an instance of the StandardScaler class
X_train = scaler_X.fit_transform(X_train) #fitting the scaler to the training data, and only training the X values
X_test = scaler_X.transform(X_test) #transforming the test data using the same scaler fitted to the training data

import math
k = int(math.sqrt(len(Y_test))) #using square root of the length of the test set to determine the number of neighbors to use in KNN
print("Number of neighbours using sqrt: ", k)

#UI set number of neighbours
neighbours_input = st.slider("Select number of neighbours", min_value=1, max_value=20, value=k)

#UI set user glucose input values for prediction
glucose_input = st.text_input("Glucose level", 100)
st.write("The glucose input is", glucose_input)
glucose_input = int(glucose_input or "100")

#UI set user BMI input values for prediction
bmi_input = st.slider("Select BMI ", min_value=18, max_value=40, value=25)
st.write("The BMI input is", bmi_input)
bmi_input= int(bmi_input)

#UI set user blood pressure input values for prediction
bloodpressure_input = st.slider("Select Blood Pressure ", min_value=50, max_value=120, value=80)
st.write("The Blood Pressure input is", bloodpressure_input)
bloodpressure_input= int(bloodpressure_input)

#UI set user insulin input values for prediction
insulin_input = st.slider("Select Insulin level ", min_value=0, max_value=300, value=100)
st.write("The Insulin input is", insulin_input)
insulin_input= int(insulin_input)

pregnancies_input = st.slider("Select number of Pregnancies ", min_value=0, max_value=6, value=1)
st.write("The number of Pregnancies input is", pregnancies_input)
pregnancies_input= int(pregnancies_input)

age_input = st.slider("Select Age ", min_value=10, max_value=100, value=30)
st.write("The Age input is", age_input)
age_input= int(age_input)

skin_thickness_input = st.slider("Select Skin Thickness ", min_value=0, max_value=100, value=20)
st.write("The Skin Thickness input is", skin_thickness_input)
skin_thickness_input= int(skin_thickness_input)


if st.button("Apply and fit"):
    classifier = KNeighborsClassifier(n_neighbors=neighbours_input, p=2, metric='manhattan') #creating an instance of the KNeighborsClassifier class with the number of neighbors determined by the square root of the length of the test set, using Manhattan distance as the metric

    classifier.fit(X_train, Y_train) #fitting the classifier to the training data

    st.success("Model fitted")

    #features must match the CSV column order: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, Age
    user_sample = np.array([[pregnancies_input, glucose_input, bloodpressure_input, skin_thickness_input, insulin_input, bmi_input, age_input]])
    user_sample = scaler_X.transform(user_sample) #scale the user input the same way as the training data
    outcome = classifier.predict(user_sample) #predicting the class of a new sample with the user input values
    st.write("Prediction for user input: ", outcome)

    Y_pred = classifier.predict(X_test)
    #print(Y_pred)

    classifier.predict(X_test[0].reshape(1, -1)) #predicting the class of the first test sample

    from sklearn.metrics import confusion_matrix, accuracy_score, f1_score

    cmatrix = confusion_matrix(Y_test, Y_pred) #creating a confusion matrix to evaluate the performance of the classifier
    st.write("Confusion Matrix: \n", cmatrix)

    accuracy = accuracy_score(Y_test, Y_pred) #calculating the accuracy of the classifier
    st.write("Accuracy: ", accuracy)


    f1 = f1_score(Y_test, Y_pred) #calculating the F1 score of the classifier
    st.write("F1 Score: ", f1)


