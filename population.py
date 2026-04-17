import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False



def login():
    st.sidebar.title("Login Page")

    username = st.sidebar.text_input("Enter a valid user name:")
    password = st.sidebar.text_input("Enter the passcode:", type="password")

    if st.sidebar.button("Login"):
        if username == "authority" and password == "12345678":
            st.session_state.logged_in = True
            st.success("Login successful ")
        else:
            st.error("Wrong credentials ")



def logout():
    st.session_state.logged_in = False



def dashboard():

    st.title("INDIAN POPULATION AND ITS GROWING TECH")

    st.sidebar.title("SELECTION")
    option = st.sidebar.selectbox(
        "Select your option",
        ["Population", "IT Companies"]
    )

    if st.sidebar.button("LOGOUT"):
        logout()

    
    if option == "Population":
        st.header("POPULATION AND LANGUAGE DATA")

        
        st.image("population.jpg", caption="Population Overview", use_container_width=True)

        data1 = pd.read_csv("india.csv")
        data1.columns = data1.columns.str.strip().str.title()

        
        search = st.text_input("Enter the state:")
        if search:
            data1 = data1[data1["State"].str.contains(search, case=False)]

        st.dataframe(data1)

        
        st.subheader("Language Distribution")

        lang_data = data1["Language"].value_counts()

        fig1, ax1 = plt.subplots()
        ax1.pie(lang_data, labels=lang_data.index, autopct="%1.1f%%", startangle=90)
        ax1.axis("equal")
        ax1.set_title("Languages")

        st.pyplot(fig1)

        
        st.subheader("State Distribution")

        state_data = data1["State"].value_counts()

        fig2, ax2 = plt.subplots()
        ax2.pie(state_data, labels=state_data.index, autopct="%1.1f%%", startangle=90)
        ax2.axis("equal")
        ax2.set_title("States")

        st.pyplot(fig2)

    
    elif option == "IT Companies":
        st.header("IT COMPANIES DATA")

        # 👉 Image
        st.image("it.jpg", caption="IT Industry Growth", use_container_width=True)

        data2 = pd.read_csv("it_companies.csv")
        st.dataframe(data2)

    
        st.subheader("City-wise Distribution")

        fig1, ax1 = plt.subplots()
        ax1.pie(
            data2["it_companies"],
            labels=data2["city"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax1.axis("equal")
        ax1.set_title("IT Companies by City")

        st.pyplot(fig1)

        
        st.subheader("Top 5 Cities")

        top_data = data2.sort_values(by="it_companies", ascending=False).head(5)

        fig2, ax2 = plt.subplots()
        ax2.pie(
            top_data["it_companies"],
            labels=top_data["city"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax2.axis("equal")
        ax2.set_title("Top 5 IT Cities")

        st.pyplot(fig2)



if st.session_state.logged_in:
    dashboard()
else:
    login()