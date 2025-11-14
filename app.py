import streamlit as st
import time
import pandas as pd
import numpy as np

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="My Portfolio",
    page_icon="🌟",
    layout="wide"
)

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Home", "Autobiography", "Portfolio"])


# -------------------------------
# HOME PAGE
# -------------------------------
if page == "Home":
    st.title("Welcome to My Portfolio")
    st.write("A simple Streamlit web app showcasing my biography and projects.")

    imageId = "1doCRTgpKS_S0SidZAzpCusR5iecXJtYP"
    image_url = f"https://drive.google.com/uc?export=view&id={imageId}"

    col1, col2 = st.columns([1, 2])
    with col1:
        st.image("Fumino.png", caption="Best Girl (Fuminon Furuhashi")

    with col2:
        st.subheader("Hello! I'm Ben 👋")
        st.write("""
        I'm an aspiring developer and technology enthusiast.  
        This is my Streamlit portfolio containing:
        - A short autobiography  
        - A showcase of my work  
        - A contact form

        Explore the pages using the sidebar!
        """)

    st.success("Site Loaded Successfully ✔️")

# -------------------------------
# AUTOBIOGRAPHY
# -------------------------------
elif page == "Autobiography":
    st.title("My Autobiography")

    st.header("About Me")
    st.write("""
    My name is **Ben**. I'm passionate about learning new technologies and building creative projects.  
    I enjoy programming, data science, visual novels, and exploring new ideas.
    """)

    with st.expander("Education Background"):
        st.write("""
        - Studying BS in Computer Science, in CITU 
        - 100 hrs in Analyzing Eroge Datasets
        """)

    with st.expander("Skills & Interests"):
        st.write("""
        - Programming: Python, Java, JavaScript  
        - Game Development: Godot, Ren'Py, JavaFX  
        - Data & AI: Machine Learning, Data Visualization  
        - Hobbies: Language learning, reading, gaming  
        """)

    st.metric("Years of Experience", 3)
    st.metric("Projects Completed", 5)

# -------------------------------
# PORTFOLIO PAGE
# -------------------------------
elif page == "Portfolio":
    st.title("My Projects")

    tab1, tab2 = st.tabs(["Web Apps", "Games"])

    with tab1:
        st.subheader("Web Applications")
        st.write("- This Streamlit app : ")
        st.write("- Vtuber themed ecommerce page")


    with tab2:
        st.subheader("Games")
        st.markdown("### • TrashDash")
        st.write("  Players compete with each other in clearing areas using various movement options. This game is my entry to Dost Level up Challenge")
        st.markdown("### • Biboo Battle")
        st.write(
            "  This is my final project for OOP1, 2 players shoot each other in a first to 5 arena platformer")
        st.markdown("### • What Remains ")
        st.write(
            "  This is my final project for OOP2, Fairly tame and innocent visual novel")




