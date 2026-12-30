import streamlit as st

st.title("RCA Activity 2")
st.header("Binary Classification")
st.subheader("Logistic Regression")

st.write("Welcome to my Machine Learning Project!")

st.write("Enter your input values:")

feature1 = st.number_input("Feature 1")
feature2 = st.number_input("Feature 2")

if st.button("Predict"):
    st.write("Your input values are:")
    st.write(feature1, feature2)