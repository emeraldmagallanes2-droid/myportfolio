import streamlit as st

st.set_page_config(page_title="My Portfolio", page_icon="🌐", layout="wide")

st.title("🌟 Welcome to My Portfolio")

st.markdown("""
Hi! I'm **Emerald** 👋  
Aspiring **IT Student / Developer**

Use the sidebar to explore:
- 🏠 Home
- 👩‍💻 About
- 🧠 Skills
- 📂 Projects
- 📞 Contact
""")

st.image("myphoto.jpg", caption="My Portfolio Banner")

st.success("✨ This is my interactive Streamlit Portfolio!")