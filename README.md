# Aadyog Collective on Streamlit

    streamlit_app/
    ├── app.py                 Streamlit entry point
    ├── requirements.txt
    ├── .streamlit/config.toml
    └── site/
        ├── index.html         the whole website
        └── img/photo-01..25.jpg

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud
1. Put this folder in a GitHub repository (app.py at the top level).
2. Go to https://share.streamlit.io, sign in with GitHub, choose New app.
3. Pick the repository and branch, set the main file path to app.py, and click Deploy.
