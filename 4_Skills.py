import streamlit as st

st.title("🧠 My Skills")

st.subheader("💻 Programming")
st.write("Python")
st.progress(75)

st.write("Java")
st.progress(60)

st.write("HTML/CSS")
st.progress(80)

st.subheader("🎨 Design")
st.write("UI/UX Design")
st.progress(85)

st.subheader("⚙️ Tools")
st.write("- VS Code")
st.write("- GitHub")
st.write("- Streamlit")

# INTERACTIVE
skill = st.radio("Which skill do you like most?", ["Python", "Design", "Web Dev"])
st.success(f"Nice! {skill} is awesome 🚀")