from base64 import b64encode
from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent
ATLAS_PATH = "other-assets/nailong-3d-gerak.png"

st.set_page_config(page_title="Study with Nailong", page_icon="📚", layout="wide")

checkpoint = (PROJECT_ROOT / "checkpoint.html").read_text(encoding="utf-8")
atlas_data = b64encode((PROJECT_ROOT / ATLAS_PATH).read_bytes()).decode("ascii")
checkpoint = checkpoint.replace(ATLAS_PATH, f"data:image/png;base64,{atlas_data}")

st.iframe(checkpoint, alt="Study with Nailong — Character Lab")
