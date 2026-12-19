
import streamlit as st
import random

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
    st.success(f"Hi {name}, your Secret Santa pick is: {santa}")
  else:
    st.warning("Not enough members to draw.")

