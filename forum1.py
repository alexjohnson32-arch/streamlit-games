import streamlit as st
from datetime import datetime
st.title("user info form")

form_values={
    "name": None,
    "height":None,
    "gender":None,
    "DOB":None,
}
min_date=datetime(1900,1,1)
max_date=datetime.now()

with st.form(key="user_info_form"):
    form_values["name"]=st.text_input("enter your name: ")
    form_values["height"]=st.number_input("enter your height(cm): ")
    form_values["gender"]= st.selectbox("Gender",["male","Female"])
    form_values["DOB"]=st.date_input('enter your birthdate: ',max_value=max_date, min_value=min_date)

    
    submit_button=st.form_submit_button(label="submit")
    st.write("after submit")
    if submit_button:
        if not all(form_values.values()):
            st.warning("please fill in all of the fields")
        else:
            st.balloons()
            st.write("### Info")
            for(key,value) in form_values.items():
                st.write(f"{key}: {value}")
