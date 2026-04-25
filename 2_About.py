import streamlit as st

st.title("👩‍💻 About Me")

st.write("""
I am a passionate IT student who loves creating systems and web applications.
I enjoy learning new technologies and improving my coding skills.
""")

st.subheader("🎓 Education")
st.write("• Senior High School Graduate")
st.write("• Studying Computer Science.")

st.subheader("🎯 Goals")
st.write("• Become a Full Stack Developer")
st.write("• Build useful applications for people")

# INTERACTIVE PART
hobby = st.selectbox("🎨 What do I enjoy?", ["Coding", "Designing", "Gaming"])
st.info(f"I enjoy {hobby}!")