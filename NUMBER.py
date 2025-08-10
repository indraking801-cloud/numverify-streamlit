# numverify_app.py

import streamlit as st
import requests

# ✅ Hardcoded API key (replace this with your real API key)
API_KEY = "f92dc3c802c4975ec40b64f12f5fa020"

def lookup_number_with_numverify(phone_number, api_key):
    url = "http://apilayer.net/api/validate"
    params = {
        "access_key": api_key,
        "number": phone_number,
        "country_code": "",
        "format": 1
    }

    response = requests.get(url, params=params)
    return response.json()

# Streamlit UI
st.set_page_config(page_title="📱 Phone Number Lookup", layout="centered")
st.title("📞 Phone Number Info:")

phone_number = st.text_input("📱 Enter Phone Number (e.g. +14155552671)")

if st.button("Lookup"):
    if not phone_number:
        st.error("Please enter a phone number.")
    else:
        with st.spinner("Looking up number..."):
            data = lookup_number_with_numverify(phone_number, API_KEY)

        if data.get("valid"):
            st.success("✅ Valid phone number!")
            st.write(f"**International Format:** {data['international_format']}")
            st.write(f"**Country:** {data['country_name']} ({data['country_code']})")
            st.write(f"**Location:** {data['location']}")
            st.write(f"**Carrier:** {data['carrier']}")
            st.write(f"**Line Type:** {data['line_type']}")
        else:
            st.error("❌ Invalid phone number or lookup failed.")
