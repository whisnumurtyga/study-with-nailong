from base64 import b64encode
from pathlib import Path

import streamlit as st


CHECKPOINT_PATH = Path(__file__).resolve().with_name("checkpoint.html")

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
for filename in ("nailong-standing.png", "nailong-reading.png", "nailong-jump-apex.png"):
    relative_path = f"other-assets/{filename}"
    sprite = b64encode((CHECKPOINT_PATH.parent / relative_path).read_bytes()).decode("ascii")
    checkpoint = checkpoint.replace(relative_path, f"data:image/png;base64,{sprite}")
st.iframe(checkpoint, alt="Study with Nailong — Character Lab")
