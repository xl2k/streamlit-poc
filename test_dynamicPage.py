import streamlit as st
import uuid
from datetime import datetime

from functools import partial

def generate_callable(return_page, page_title):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def dynamic_page():
        st.title("Dynamic Page {page_title}")
        st.write(f"Page Title: {page_title}")
        st.write(f"Generated at: {timestamp}")
        if st.button("Close", key=f"close_{page_title}"):
            for i, page in enumerate(st.session_state.pages):
                if page.title == page_title:
                    st.session_state.pages.pop(i)
                    st.switch_page(return_page)
                    break
    dynamic_page.__name__ = f"{page_title}"
    return dynamic_page

# Main app logic
st.title("Main Page")
about = st.Page("test_about.py", title="About", icon=":material/dashboard:")

if 'pages' not in st.session_state:
    st.session_state.pages = []

menu = {
    "Help": [about],
    "Viewers": st.session_state.pages
}

pg = st.navigation(menu)

if st.button("Create and Navigate to Dynamic Page"):
    page_title = f"page_{uuid.uuid4().hex}"
    new_page = st.Page(generate_callable(pg, page_title), title=page_title)
    st.session_state.pages.append(new_page)
    st.switch_page(new_page)

if pg:
    pg.run()
