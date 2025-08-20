import streamlit as st
import uuid
from datetime import datetime

from functools import partial



def generate_callable():
    unique_id = uuid.uuid4()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def dynamic_page():
        st.title("Dynamic Page")
        st.write(f"Unique ID: {unique_id}")
        st.write(f"Generated at: {timestamp}")

    dynamic_page.__name__ = f"page_{unique_id.hex}"
    return dynamic_page

# Main app logic
st.title("Main Page")
about = st.Page("test_about.py", title="About", icon=":material/dashboard:")


if 'pages' not in st.session_state:
    st.session_state.pages = []



if st.button("Create and Navigate to Dynamic Page"):

    new_page = st.Page(generate_callable()) 
    st.session_state.pages.append(new_page)
    st.switch_page(new_page)


menu= {
    "Help": [about],
    "Viewers": st.session_state.pages
}

pg = st.navigation(menu)

pg.run()

