import streamlit as st
import requests

st.title("Yellow Bank Agent")

phone = st.text_input("Phone")
dob = st.text_input("DOB")

if st.button("Send OTP"):

    res = requests.post(
        "http://localhost:8000/collect-details",
        params={"phone": phone, "dob": dob}
    )

    st.write(res.json())


otp = st.text_input("OTP")

if st.button("Verify OTP"):

    res = requests.post(
        "http://localhost:8000/verify-otp",
        params={"otp": otp}
    )

    st.write(res.json())