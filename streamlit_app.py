from base64 import b64encode
from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent
ATLAS_PATH = "other-assets/nailong-3d-gerak.png"

st.set_page_config(page_title="Study with Nailong", page_icon="📚", layout="wide")

checkpoint = (PROJECT_ROOT / "checkpoint.html").read_text(encoding="utf-8")
atlas_data = b64encode((PROJECT_ROOT / ATLAS_PATH).read_bytes()).decode("ascii")
checkpoint = checkpoint.replace(ATLAS_PATH, f"data:image/png;base64,{atlas_data}")

st.html("""
    <style>
        .stApp {
            background: radial-gradient(ellipse at 19% -10%, #ffefc9 0, transparent 42%),
                        linear-gradient(145deg, #f8f7f1, #f3f6f0);
        }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stMainBlockContainer"] { padding: 3.5rem 0 0; }
        iframe[title="Study with Nailong — Character Lab"] {
            min-height: calc(100dvh - 3.5rem);
        }
    </style>
""")
st.iframe(checkpoint, alt="Study with Nailong — Character Lab")
