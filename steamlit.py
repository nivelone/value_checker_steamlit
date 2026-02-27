import streamlit as st
st.title("Aman Even or odd Checker")


number=st.number_input("Enter a number :")

if st.button("Check"):
    if number%2==0:
        st.success("the number is even")
    else:

        st.warning("the number is odd")    
