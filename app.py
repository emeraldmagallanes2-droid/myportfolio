import streamlit as st

st.set_page_config(page_title="Creative Portfolio", page_icon="✨", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    body {
        background-color: #0f172a;
        color: white;
    }
    .stButton>button {
        background-color: #22c55e;
        color: white;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("✨ Creative Portfolio")

st.write("""
Welcome to my interactive portfolio!  
Use the sidebar to explore.
""")

st.success("🔥 Designed with style + interaction")