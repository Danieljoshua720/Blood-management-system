import streamlit as st
from auth import admin_login
from donor import add_donor, get_donors
from blood_stock import get_stock, issue_blood

st.set_page_config("Blood Management System", layout="wide")
st.title("🩸 Blood Management System")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------- LOGIN ----------
if not st.session_state.logged_in:
    st.subheader("🔐 Admin Login")

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if admin_login(user, pwd):
            st.session_state.logged_in = True
            st.success("Login Successful")
        else:
            st.error("Invalid credentials")

# ---------- DASHBOARD ----------
else:
    menu = st.sidebar.selectbox(
        "Menu",
        ["Add Donor", "View Donors", "Blood Stock", "Issue Blood"]
    )

    # ADD DONOR
    if menu == "Add Donor":
        st.subheader("➕ Add Donor")
        name = st.text_input("Name")
        age = st.number_input("Age", 18, 60)
        bg = st.selectbox("Blood Group",
            ['A+','A-','B+','B-','O+','O-','AB+','AB-'])
        phone = st.text_input("Phone")
        city = st.text_input("City")

        if st.button("Add"):
            add_donor(name, age, bg, phone, city)
            st.success("Donor Added Successfully")

    # VIEW DONORS
    elif menu == "View Donors":
        st.subheader("📋 Donor List")
        st.table(get_donors())

    # BLOOD STOCK
    elif menu == "Blood Stock":
        st.subheader("📦 Blood Stock")
        st.table(get_stock())

    # ISSUE BLOOD
    elif menu == "Issue Blood":
        st.subheader("🩸 Issue Blood")
        bg = st.selectbox("Select Blood Group",
            ['A+','A-','B+','B-','O+','O-','AB+','AB-'])

        if st.button("Issue"):
            issue_blood(bg)
            st.success("Blood Issued Successfully")
