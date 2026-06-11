import streamlit as st
import pandas as pd

st.title("Student Management System")

name = st.text_input("Student Name")
age = st.number_input("Age", min_value=1)
course = st.text_input("Course")

if st.button("Save"):
    data = pd.DataFrame({
        "Name":[name],
        "Age":[age],
        "Course":[course]
    })

    data.to_csv("students.csv", mode="a", header=False, index=False)

    st.success("Student Saved Successfully")