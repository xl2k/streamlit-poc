
import streamlit as st

st.set_page_config(layout="wide")

# --- SESSION STATE INITIALIZATION ---
if 'pages' not in st.session_state:
    st.session_state.pages = ["Home", "About", "Contact"]
    # Store the index of the selected page. Default to 0 (Home)
    st.session_state.selected_page_index = 0

# --- PAGE CONTENT AND MANAGEMENT LOGIC ---
def show_page_content(page_name):
    st.title(page_name)

    if page_name == "Home":
        st.write("Welcome to the Home page! Use the forms below to manage the navigation pages.")
        st.markdown("---")
        
        st.subheader("Add a New Page")
        with st.form("add_page_form", clear_on_submit=True):
            new_page_name = st.text_input("New Page Name")
            submitted = st.form_submit_button("Add Page")
            if submitted and new_page_name:
                if new_page_name not in st.session_state.pages:
                    st.session_state.pages.append(new_page_name)
                    # --- NAVIGATION LOGIC ---
                    # Set the index to the last element, which is the new page
                    st.session_state.selected_page_index = len(st.session_state.pages) - 1
                    st.success(f"Page '{new_page_name}' added! Navigating...")
                    st.rerun()
                else:
                    st.warning("Page with this name already exists.")

        st.subheader("Remove an Existing Page")
        if len(st.session_state.pages) > 1:
            page_to_remove = st.selectbox(
                "Select a page to remove",
                options=[p for p in st.session_state.pages if p != "Home"]
            )
            if st.button(f"Remove '{page_to_remove}' Page", type="primary"):
                st.session_state.pages.remove(page_to_remove)
                # --- NAVIGATION LOGIC ---
                # Reset selection to Home page to avoid index errors
                st.session_state.selected_page_index = 0
                st.rerun()
        else:
            st.info("Only the Home page is left. You cannot remove it.")

    else:
        st.write(f"Welcome to the {page_name} page!")
        st.write("This content is dynamically rendered based on your sidebar selection.")

# --- SIDEBAR ---
with st.sidebar:
    st.title("📄 Navigation")

    # Callback function to update the selected_page_index when the user clicks the radio button
    def update_nav_selection():
        st.session_state.selected_page_index = st.session_state.pages.index(st.session_state.nav_key)

    st.radio(
        "Go to",
        options=st.session_state.pages,
        label_visibility="collapsed",
        # The index is now controlled by our session state variable
        index=st.session_state.selected_page_index,
        # The on_change callback updates the index in the session state
        on_change=update_nav_selection,
        # A key is required for the on_change callback to work
        key='nav_key'
    )

# --- MAIN CONTENT AREA ---
# Get the currently selected page name using the index from session state
selected_page_name = st.session_state.pages[st.session_state.selected_page_index]
show_page_content(selected_page_name)

