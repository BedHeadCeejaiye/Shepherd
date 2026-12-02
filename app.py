import base64
import json
import os
import re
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
sounds_dir = os.path.join(base_dir, "sounds")


def to_data_uri(filename: str):
    path = os.path.join(sounds_dir, filename)
    if not os.path.exists(path):
        return None
    with open(path, "rb") as audio_file:
        encoded = base64.b64encode(audio_file.read()).decode("utf-8")
    return f"data:audio/mpeg;base64,{encoded}"


creepy_uri = to_data_uri("Creepy Suspense (Horror Thriller Sound) - Sound Effect for editing.mp3")
chase_uri = to_data_uri("Jumpscare Chase (Horror Sound) - Sound Effect for editing.mp3")
rising_uri = to_data_uri("Rising Suspense (with Horror Flare) - Sound Effect for Editing.mp3")
whisper_uri = to_data_uri("Horror Whispering (Ghost talking) - Sound Effect for editing.mp3")

sound_map = {
    "sheolCue": creepy_uri or "sounds/Creepy%20Suspense%20%28Horror%20Thriller%20Sound%29%20-%20Sound%20Effect%20for%20editing.mp3",
    "abaddonStart": chase_uri or "sounds/Jumpscare%20Chase%20%28Horror%20Sound%29%20-%20Sound%20Effect%20for%20editing.mp3",
    "abyssBg": rising_uri or "sounds/Rising%20Suspense%20%28with%20Horror%20Flare%29%20-%20Sound%20Effect%20for%20Editing.mp3",
    "whisperCue": whisper_uri or "sounds/Horror%20Whispering%20%28Ghost%20talking%29%20-%20Sound%20Effect%20for%20editing.mp3",
    "pickup": creepy_uri or "sounds/Creepy%20Suspense%20%28Horror%20Thriller%20Sound%29%20-%20Sound%20Effect%20for%20editing.mp3",
    "doorThreshold": creepy_uri or "sounds/Creepy%20Suspense%20%28Horror%20Thriller%20Sound%29%20-%20Sound%20Effect%20for%20editing.mp3",
    "trueEnding": rising_uri or "sounds/Rising%20Suspense%20%28with%20Horror%20Flare%29%20-%20Sound%20Effect%20for%20Editing.mp3",
}

missing_files = [
    name
    for name, uri in [
        ("Creepy Suspense (Horror Thriller Sound) - Sound Effect for editing.mp3", creepy_uri),
        ("Jumpscare Chase (Horror Sound) - Sound Effect for editing.mp3", chase_uri),
        ("Rising Suspense (with Horror Flare) - Sound Effect for Editing.mp3", rising_uri),
        ("Horror Whispering (Ghost talking) - Sound Effect for editing.mp3", whisper_uri),
    ]
    if uri is None
]

if missing_files:
    st.warning("Missing audio files in `sounds/`: " + ", ".join(missing_files))

if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        game_html = f.read()

    replacement = f"const SOUND_FILES = {json.dumps(sound_map)};"
    updated_html, count = re.subn(
        r"const SOUND_FILES\s*=\s*\{.*?\};",
        lambda _: replacement,
        game_html,
        count=1,
        flags=re.DOTALL,
    )
    if count == 0:
        st.warning("Could not locate `const SOUND_FILES = { ... };` in `game.html`; using existing audio paths.")
        updated_html = game_html

    components.html(updated_html, height=540)
else:
    st.error("Error: Could not find `game.html` in the project directory.")

with st.expander("About this game"):
    st.write("A simple peaceful farming game... or is it? Collect items and explore your surroundings.")
