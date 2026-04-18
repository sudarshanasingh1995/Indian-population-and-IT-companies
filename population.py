import streamlit as st 
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="India Tech Dashboard", layout="wide")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.title("Login Page")
        username = st.text_input("Enter a valid user name:-")
        passcode = st.text_input("enter the passcode:-", type="password")
        if st.button("login", use_container_width=True):
            if username == "authority" and passcode == "12345678":
                st.session_state.logged_in = True
                st.success("login successful")
                st.rerun()
            else:
                st.error("wrong credentials")

def logout():
    st.session_state.logged_in = False
    st.rerun()

def dashboard():
    st.title("📊 INDIAN POPULATION AND ITS GROWING TECH")

    st.sidebar.title("SELECTION")
    option = st.sidebar.selectbox("select your option", ["1. population", "2.IT companies"])

    if st.sidebar.button("LOGOUT"):
        logout()
        
    st.markdown("---")

    # Data based on selected option
    if option == "1. population":
        st.header("👥 Population and Language Dashboard")
        
        # Read and clean data
        data1 = pd.read_csv("india.csv")
        data1.columns = data1.columns.str.strip()
        if 'State' in data1.columns:
            data1['State'] = data1['State'].astype(str).str.strip()
            
        # Top-level metrics
        total_pop = data1['Population'].sum()
        total_states = len(data1)
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Population (Millions)", f"{total_pop}")
        m2.metric("Total States/UTs", f"{total_states}")
        m3.metric("Most Populous", data1.loc[data1['Population'].idxmax(), 'State'] if not data1.empty else "N/A")
        
        st.markdown("---")
        
        # Search option
        search_query = st.text_input("🔍 Search by State or Language", "")
        if search_query:
            filtered_data = data1[
                data1['State'].str.contains(search_query, case=False, na=False) |
                data1['Language'].str.contains(search_query, case=False, na=False)
            ]
        else:
            filtered_data = data1

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Data Table")
            st.dataframe(filtered_data, use_container_width=True)
            try:
                st.image("population image.png", caption="Population Overview", use_container_width=True)
            except:
                pass

        with col2:
            st.subheader("Population Distribution (Pie Chart)")
            if not filtered_data.empty:
                fig, ax = plt.subplots(figsize=(8, 8))
                fig.patch.set_alpha(0.0)
                ax.patch.set_alpha(0.0)
                ax.pie(filtered_data['Population'], labels=filtered_data['State'], autopct='%1.1f%%', startangle=140)
                ax.axis('equal')
                st.pyplot(fig)
            else:
                st.warning("No data found for your search.")
                
            st.subheader("Population by State (Bar Chart)")
            if not filtered_data.empty:
                st.bar_chart(filtered_data.set_index("State")["Population"])


    elif option == "2.IT companies":
        st.header("💻 IT Companies Dashboard")
        
        # Read and clean data
        data2 = pd.read_csv("ITcompanies.csv")
        data2.columns = data2.columns.str.strip()
        if 'STATE' in data2.columns:
            data2['STATE'] = data2['STATE'].astype(str).str.strip()
        if 'CITY' in data2.columns:
            data2['CITY'] = data2['CITY'].astype(str).str.strip()
            
        it_col = data2.columns[2] # usually 'IT comanies'
        
        # Top-level metrics
        total_it = data2[it_col].sum()
        total_cities = len(data2)
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Total IT Companies", f"{total_it:,}")
        m2.metric("Cities Tracked", f"{total_cities}")
        m3.metric("Top City", data2.loc[data2[it_col].idxmax(), 'CITY'] if not data2.empty else "N/A")
        
        st.markdown("---")
        
        # Search option
        search_query = st.text_input("🔍 Search by State or City", "")
        if search_query:
            filtered_data = data2[
                data2['STATE'].str.contains(search_query, case=False, na=False) |
                data2['CITY'].str.contains(search_query, case=False, na=False)
            ]
        else:
            filtered_data = data2

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Data Table")
            st.dataframe(filtered_data, use_container_width=True)
            try:
                st.image("IT image.png", caption="IT Companies Overview", use_container_width=True)
            except:
                pass

        with col2:
            st.subheader("IT Companies Distribution (Pie Chart)")
            if not filtered_data.empty:
                fig, ax = plt.subplots(figsize=(8, 8))
                fig.patch.set_alpha(0.0)
                ax.patch.set_alpha(0.0)
                ax.pie(filtered_data[it_col], labels=filtered_data['CITY'], autopct='%1.1f%%', startangle=140)
                ax.axis('equal')
                st.pyplot(fig)
            else:
                st.warning("No data found for your search.")
                
            st.subheader("IT Companies by City (Bar Chart)")
            if not filtered_data.empty:
                st.bar_chart(filtered_data.set_index("CITY")[it_col])


def main():
    if not st.session_state.logged_in:
        login()
    else:
        dashboard()

if __name__ == "__main__":
    main()



