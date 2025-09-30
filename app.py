import streamlit as st
import pandas as pd
import pickle

st.title('Churn Detection')
pip =pickle.load(open('pip.pickle','rb'))

geo = ['France', 'Spain', 'Germany']
credit_score= st.slider('Credit Score',0,1000)
Geogrphy = st.selectbox('Geography',geo)
Gender= st.radio("Gender",['Male','Female'])
Age = st.slider('Age',0,100)
Tenure = st.number_input("Tenure Age",0,100)
Balance = st.number_input('Balance')
num_of_products = st.number_input('Number of Products use',0,100)
Crcard= 1.0 if  st.radio('Credit Card',["Yes","No"])=="Yes" else 0.0

active =0.0 if  st.radio('Active',['Yes','No']) == "Yes" else 1.0


salary = st.number_input('Estimated Salary')
if st.button('Predict'):
    input= pd.DataFrame({'CreditScore':[credit_score],'Geography':[geo],"Gender":[Gender],'Age':[Age],"Tenure":[Tenure],"Balance":[Balance],"NumOfProducts":[num_of_products],"HasCrCard":[Crcard],"IsActiveMember":[active],"EstimatedSalary":[salary]})
    Result = pip.predict(input)
    if(Result>0.5):
        st.text("Your Customer is Risk of Churn ")
    else:
        st.text("Your Customer is not a Risk of Churn")