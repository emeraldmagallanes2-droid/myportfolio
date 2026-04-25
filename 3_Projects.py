import streamlit as st

st.title("📂 My Projects")

projects = {
    "📌 Motor Ride Habal-Habal in Bugtong Mandaon Masbate": "Habal-Habal online Motor ride.",
    "🌐 Wedding Gown Boutique Website": "A responsive website for Online Reservation.",
    "💳 Simple Banking System": "Handles deposits, withdrawals, and balance."
}

for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)

# INTERACTIVE
choice = st.selectbox("Select a project to rate:", list(projects.keys()))
rating = st.slider("Rate this project ⭐", 1, 5)

st.write(f"You rated {choice} with {rating} stars ⭐")