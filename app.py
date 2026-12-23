
import base64
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Aadyog Collective | Event Design & Production",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent

# ----------------------------------
# FIND WEBSITE HTML
# ----------------------------------

HTML_CANDIDATES = [
    BASE_DIR / "site" / "index.html",
    BASE_DIR / "index.html",
]

HTML_FILE = next(
    (p for p in HTML_CANDIDATES if p.is_file()),
    None
)

# ----------------------------------
# FIND WEBSITE PHOTOS
# ----------------------------------

PHOTO_DIRS = [
    BASE_DIR / "site" / "img",
    BASE_DIR / "site",
    BASE_DIR / "img",
    BASE_DIR,
]


def find_photo(filename):
    for folder in PHOTO_DIRS:
        path = folder / filename
        if path.is_file():
            return path

    return None


def inline_photo(match):
    filename = match.group(1)
    photo_path = find_photo(filename)

    if photo_path is None:
        return match.group(0)

    try:
        data = photo_path.read_bytes()
        encoded = base64.b64encode(data).decode("utf-8")

        return f"data:image/jpeg;base64,{encoded}"

    except OSError:
        return match.group(0)


# ----------------------------------
# BUILD WEBSITE
# ----------------------------------

def build_html():

    if HTML_FILE is None:
        st.error("Website file index.html was not found.")

        st.write("Expected locations:")

        st.code(
            "site/index.html\n"
            "or\n"
            "index.html"
        )

        st.write("Files found in repository:")

        for item in BASE_DIR.iterdir():
            st.write(item.name)

        st.stop()

    html = HTML_FILE.read_text(encoding="utf-8")

    # Remove social preview image metadata
    html = re.sub(
        r'<meta property="og:image"[^>]*>',
        '',
        html,
        flags=re.IGNORECASE
    )

    # Embed all photo references
    html = re.sub(
        r'(?:img/)?(photo-\d{2}\.jpg)',
        inline_photo,
        html
    )

    return html


# ----------------------------------
# DISPLAY WEBSITE
# ----------------------------------

try:
    html_page = build_html()

    components.html(
        html_page,
        height=950,
        scrolling=True
    )

except Exception as error:
    st.error("Aadyog Collective website could not load.")
    st.exception(error)
