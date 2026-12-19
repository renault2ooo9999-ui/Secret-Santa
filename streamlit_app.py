
import base64
import random
import streamlit as st


def get_base64_of_bin_file(bin_file):
  with open(bin_file, 'rb') as f:
    data = f.read()
  return base64.b64encode(data).decode()


def set_png_as_page_bg(png_file):
  bin_str = get_base64_of_bin_file(png_file)
  page_bg_img = f"""
    <style>
    .stApp {{
    background-image: url("data:image/png;base64,{bin_str}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
    }}
    </style>
    """
  st.markdown(page_bg_img, unsafe_allow_html=True)


# ബാക്ക്ഗ്രൗണ്ട് ഇമേജ് സെറ്റ് ചെയ്യുന്നു
set_png_as_page_bg('file_00000000beb08208a0900dd5d13e4617.png')

st.title('🎄 Secret Santa Game 🎅')

if 'members' not in st.session_state:
  st.session_state.members = [
      'Ponnu',
      'Kuttuzz',
      'Kuttappey',
      'Ajay',
      'Unni',
      'Unnikutty',
      'Meenu',
  ]

name = st.selectbox('Select your name', st.session_state.members)

remaining = [m for m in st.session_state.members if m != name]

if st.button('Draw Names'):
  if remaining:
    santa = random.choice(remaining)
    st.balloons()
    st.success(f'Hi {name}, your Secret Santa pick is: {santa}')

    # സാന്താ ഇമേജ് ഡിസ്പ്ലേ ചെയ്യുന്നു
    santa_img_base64 = get_base64_of_bin_file('file_0000000040ac8211abc268fe41b20954.png')
    st.markdown(
        f'<img'
        f' src="data:image/png;base64,{santa_img_base64}" width="300">'
        ' style="display:block; margin:auto;" />',
        unsafe_allow_html=True,
    )
  else:
    st.warning('Not enough members to draw.')
