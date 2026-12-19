import random
import streamlit as st

st.title("Secret Santa Game")

if "members" not in st.session_state:
    st.session_state.members = [
        "Ponnu",
        "kuttuzz",
        "kuttappey",
        "Ajay",
        "unni",
        "Unnikutty",
        "Meenu",
    ]

name = st.selectbox("Select your name", st.session_state.members)

if st.button("Draw Names"):
    remaining = [m for m in st.session_state.members if m != name]
    if remaining:
        santa = random.choice(remaining)
        st.balloons()
        st.success(f"Hi {name}, your Secret Santa pick is: {santa}")
        st.image(
            "https://images.unsplash.com/photo-1543589077-47d81606c1bf?auto=format&fit=crop&q=80",
            width=300,
        )
    else:
        st.warning("Not enough members to draw.")
        
