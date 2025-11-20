import streamlit as st
 
def umwandeln (zahl1):
    umw=zahl1*1000
    return umw

eingabe=st.number_input("Bitte gib eine Nummer ein!")
ButtonCalculate=st.button("Calculate!")
if ButtonCalculate:
    st.write("kg in g:",umwandeln(eingabe))
 
st.image("image.png", width=400)