from base64 import b64encode
from pathlib import Path

import streamlit as st


CHECKPOINT_PATH = Path(__file__).resolve().with_name("checkpoint.html")
READING_SPRITE = "other-assets/nailong-reading.png"

st.set_page_config(page_title="Study with Nailong", page_icon="📚", layout="wide")

st.html("""
    <style>
        .stApp {
            background: radial-gradient(ellipse at 19% -10%, #ffefc9 0, transparent 42%),
                        linear-gradient(145deg, #f8f7f1, #f3f6f0);
        }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stMainBlockContainer"] { padding: 2.75rem 0 0; }
        iframe[title="Study with Nailong — Character Lab"] {
            min-height: calc(100dvh - 2.75rem);
        }
    </style>
""")
checkpoint = CHECKPOINT_PATH.read_text(encoding="utf-8")
reading_sprite = b64encode((CHECKPOINT_PATH.parent / READING_SPRITE).read_bytes()).decode("ascii")
checkpoint = checkpoint.replace(READING_SPRITE, f"data:image/png;base64,{reading_sprite}")
st.iframe(checkpoint, alt="Study with Nailong — Character Lab")
