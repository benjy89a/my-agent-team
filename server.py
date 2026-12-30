"""Vercel 배포용 진입점. 로컬에서는 `streamlit run app.py`를 쓰면 된다."""

from pathlib import Path

import streamlit as st

app = st.App(Path(__file__).parent / "app.py")
