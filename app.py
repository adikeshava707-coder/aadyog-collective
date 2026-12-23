"""Aadyog Collective: Streamlit wrapper for the event-design website.

The whole website (HTML, CSS and JavaScript) lives in site/index.html and the
photos in site/img/. This app reads them, embeds the photos into the page and
shows it full-screen inside Streamlit.
"""
import base64
import re
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Aadyog Collective | Event Design & Production",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

SITE_DIR = Path(__file__).parent / "site"


@st.cache_data(show_spinner=False)
def build_html() -> str:
    """Return index.html with every photo embedded as a data URI."""
    html = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    # The social-preview tag is useless inside Streamlit, so drop it.
    html = re.sub(r'<meta property="og:image"[^>]*>', "", html)

    def inline_photo(match: re.Match) -> str:
        data = (SITE_DIR / match.group(1)).read_bytes()
        return '"data:image/jpeg;base64,' + base64.b64encode(data).decode() + '"'

    return re.sub(r'"(img/photo-\d{2}\.jpg)"', inline_photo, html)


# Hide Streamlit's own menu, header and footer, and let the site fill the screen.
st.markdown(
    """
    <style>
      #MainMenu, header, footer,
      [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"] { display: none !important; }
      .stApp { background: #0B0C10; }
      .block-container { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      iframe { height: 100vh !important; width: 100% !important; border: 0; display: block; }
    </style>
    """,
    unsafe_allow_html=True,
)

html_page = build_html()
if hasattr(st, "iframe"):  # current Streamlit
    st.iframe(html_page, height=900)
else:  # older Streamlit versions
    import streamlit.components.v1 as components

    components.html(html_page, height=900, scrolling=True)
