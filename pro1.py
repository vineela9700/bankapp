import streamlit as st

st.title("bankapplication")
st.button("tranfer")

amount=st.text_input("enter amount")
st.header("header")
st.radio("select 1",["opt1","opt2"])
st.date_input("pick date")
st.time_input("time--input")
st.chat_input("enter your msg")
st.audio_input("add your audio")
