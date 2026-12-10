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
st.caption("Click inside the game box, then use **WASD** / **Arrow Keys**, a **controller**, or the on-screen **joystick** on touch devices.")

base_dir = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(base_dir, "game.html")
assets_dir = os.path.join(base_dir, "assets")

MIME_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}

def encode_image(fpath, ext):
    with open(fpath, "rb") as img_f:
        b64 = base64.b64encode(img_f.read()).decode("ascii")
    return f"data:{MIME_TYPES[ext]};base64,{b64}"


asset_map = {}
if os.path.isdir(assets_dir):
    for fname in sorted(os.listdir(assets_dir)):
        ext = os.path.splitext(fname)[1].lower()
        if ext in MIME_TYPES:
            asset_map[fname] = encode_image(os.path.join(assets_dir, fname), ext)

# The repo keeps the RTU logo in a folder named "LOGO." (with the dot).
# Embed it directly so the game doesn't depend on a GitHub download.
logo_dir = os.path.join(base_dir, "LOGO.")
if os.path.isdir(logo_dir):
    logo_files = [
        f for f in sorted(os.listdir(logo_dir))
        if os.path.splitext(f)[1].lower() in MIME_TYPES
    ]
    if logo_files:
        # prefer a file with "rtu" in its name, otherwise take the first image
        pick = next((f for f in logo_files if "rtu" in f.lower()), logo_files[0])
        asset_map["rtu_logo" + os.path.splitext(pick)[1].lower()] = encode_image(
            os.path.join(logo_dir, pick), os.path.splitext(pick)[1].lower()
        )

if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        game_html = f.read()

    inject_script = f"<script>window.CLOVER_ASSETS = {json.dumps(asset_map)};</script>"
    if "</head>" in game_html:
        game_html = game_html.replace("</head>", f"{inject_script}\n</head>", 1)
    else:
        game_html = f"{inject_script}\n{game_html}"

    components.html(game_html, height=700)
else:
    st.error("Error: Could not find `game.html` in the project directory.")

with st.expander("About this game"):
    st.write("A simple peaceful farming game... or is it? Collect items and explore your surroundings.")
