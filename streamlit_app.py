import random
import streamlit as st


def set_page_bg(image_url):
  page_bg_img = f"""
    <style>
    .stApp {{
        background-color: #0b251a;
        background-image: url("{image_url}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    h1 {{
        background-color: rgba(0, 0, 0, 0.6);
        color: #ff3333 !important;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        text-shadow: 2px 2px 4px #000;
        font-family: 'Courier New', Courier, monospace;
    }}
    </style>
    """
  st.markdown(page_bg_img, unsafe_allow_html=True)


# നിങ്ങളുടെ ബാക്ക്ഗ്രൗണ്ട് ചിത്രത്തിന്റെ GitHub Raw URL ഇവിടെ നൽകുക
set_page_bg(
    "https://raw.githubusercontent.com/renault2ooo9999-ui/Secret-Santa/refs/heads/main/file_00000000beb08208a0900dd5d13e4617.png"
)

st.title("🎄 Secret Santa Game 🎅")

if "members" not in st.session_state:
  st.session_state.members = [
      "Ponnu",
      "Kuttuzz",
      "Kuttappey",
      "Ajay",
      "Unni",
      "Unnikutty",
      "Meenu",
  ]

name = st.selectbox("Select your name", st.session_state.members)

remaining = [m for m in st.session_state.members if m != name]

if st.button("Draw Names"):
  if remaining:
    santa = random.choice(remaining)
    st.balloons()
    st.success(f"Hi {name}, your Secret Santa pick is:")

    # പേര് ആനിമേഷനിൽ കാണിക്കുന്നു
    st.markdown(
        f"""
        <style>
        @keyframes pop {{
            0% {{ opacity: 0; transform: scale(0.5); }}
            80% {{ transform: scale(1.1); }}
            100% {{ opacity: 1; transform: scale(1); }}
        }}
        .winner-text {{
            font-family: 'Courier New', Courier, monospace;
            font-size: 3rem;
            font-weight: bold;
            text-align: center;
            background-color: rgba(255, 255, 255, 0.95);
            color: #b30000;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.5);
            animation: pop 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
            margin-top: 20px;
            border: 2px solid #ffcc00;
        }}
        </style>
        <div class="winner-text">🎉 {santa} 🎉</div>
        """,
        unsafe_allow_html=True,
    )
  else:
    st.warning("Not enough members to draw.")
