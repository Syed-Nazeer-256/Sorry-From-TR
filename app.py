from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Sorry Navya", page_icon="♥", layout="wide")

# make the animation fill the whole browser window
st.html("""<style>
.stApp { background: #000; }
header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
.block-container, [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 100% !important; }
[data-testid="stVerticalBlock"] { gap: 0 !important; }
iframe[data-testid="stIFrame"] { display: block; width: 100vw; height: 100vh !important; height: 100dvh !important; border: 0; }
</style>""")

st.iframe(Path(__file__).with_name("index.html"), height=800)
