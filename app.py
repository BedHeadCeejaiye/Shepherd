import base64
import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="The Shepherd's Pasture",
    page_icon="🐑",
    layout="centered"
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🐑 The Shepherd's Pasture")
st.caption("Click inside the game box, then use **WASD** or **Arrow Keys** to move.")

base_dir = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(base_dir, "game.html")
assets_dir = os.path.join(base_dir, "assets")

asset_map = {}
if os.path.isdir(assets_dir):
    for fname in sorted(os.listdir(assets_dir)):
        if fname.lower().endswith(".png"):
            fpath = os.path.join(assets_dir, fname)
            with open(fpath, "rb") as img_f:
                b64 = base64.b64encode(img_f.read()).decode("ascii")
            asset_map[fname] = f"data:image/png;base64,{b64}"

if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        game_html = f.read()

    inject_script = f"<script>window.CLOVER_ASSETS = {json.dumps(asset_map)};</script>"
    if "</head>" in game_html:
        game_html = game_html.replace("</head>", f"{inject_script}\n</head>", 1)
    else:
        game_html = f"{inject_script}\n{game_html}"

    components.html(game_html, height=620)
else:
    st.error("Error: Could not find `game.html` in the project directory.")

with st.expander("About this game"):
    st.write("A simple peaceful farming game... or is it? Collect items and explore your surroundings.")
