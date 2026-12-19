import random
import streamlit as st

# Custom styling for Christmas theme
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b251a;
        background-image: url('https://images.unsplash.com/photo-1606869608246-ee7673c6665b?auto=format&fit=crop&q=80');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    h1 {
        color: #d42426 !important;
        font-family: 'Courier New', Courier, monospace;
        text-shadow: 2px 2px 4px #000000;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🎄 Secret Santa Game 🎄")

if "members" not in st.session_state:
    st.session_state.members = [
        "Ponnu",
        "Kuttuzz",
        "Kuttappey",
        "Ajay",
        "Unni",
        "Unnikutty",
        "Meenu"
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
            width=300
        )
    else:
        st.warning("Not enough members to draw.")
        
