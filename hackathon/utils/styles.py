import streamlit as st

def init_state():
    if "theme" not in st.session_state:
        st.session_state.theme = "light"

def toggle_theme():
    if st.session_state.theme == "light":
        st.session_state.theme = "dark"
    else:
        st.session_state.theme = "light"

def get_current_theme():
    if "theme" not in st.session_state:
        st.session_state.theme = "light"
    return st.session_state.theme

def load_css():
    theme = get_current_theme()
    
    if theme == "light":
        # Light Theme Variables
        bg_app = "#f0f2f6"
        bg_card = "#ffffff"
        text_main = "#2c3e50"
        text_sec = "#6c757d"
        primary = "#007bff"
        shadow = "rgba(0,0,0,0.1)"
    else:
        # Dark Theme Variables
        bg_app = "#0e1117"
        bg_card = "#262730"
        text_main = "#fafafa"
        text_sec = "#a0a0a0"
        primary = "#4da4ff"
        shadow = "rgba(255,255,255,0.05)"

    return f"""
    <style>
    /* Global Transition */
    * {{
        transition: background-color 0.3s ease, color 0.3s ease;
    }}
    
    /* Main App Background */
    .stApp {{
        background-color: {bg_app};
    }}
    
    /* Text Colors */
    h1, h2, h3, h4, h5, h6, strong {{
        color: {text_main} !important;
    }}
    
    p, li, label, .stMarkdown, .stText {{
        color: {text_main} !important;
    }}
    
    .stCaption {{
        color: {text_sec} !important;
    }}
    
    /* Card/Container Style */
    .css-1r6slb0, .css-12oz5g7, .stCard {{
        background-color: {bg_card};
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px {shadow};
        border: 1px solid {shadow};
    }}
    
    /* Expander */
    .streamlit-expanderHeader {{
        background-color: {bg_card};
        color: {text_main};
    }}
    .streamlit-expanderContent {{
        background-color: {bg_card};
        color: {text_main};
    }}

    /* Buttons */
    .stButton>button {{
        border-radius: 25px;
        background-color: {primary};
        color: white;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
    }}
    
    .stButton>button:hover {{
        filter: brightness(1.2);
        box-shadow: 0 5px 15px rgba(0,123,255,0.3);
    }}
    
    /* Chat Messages */
    .stChatMessage {{
        background-color: {bg_card};
        border-radius: 15px;
        border: 1px solid {shadow};
    }}
    
    /* Metrics */
    [data-testid="stMetricValue"] {{
        color: {primary} !important;
    }}

    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {bg_card};
    }}
    </style>
    """

def theme_toggle_header():
    init_state()
    
    # CSS injection
    st.markdown(load_css(), unsafe_allow_html=True)
    
    # Toggle visible in top right via columns
    # We use a container to push it to the right
    col1, col2 = st.columns([12, 1])
    with col2:
        current_theme = st.session_state.theme
        btn_emoji = "🌑" if current_theme == "light" else "☀️" # Moon for night mode, Sun for day mode logic
        
        # Use a callback to avoid potential rerun loops or complex logic in main script
        if st.button(btn_emoji, key="theme_toggle_btn", help="Toggle Theme"):
            toggle_theme()
            st.rerun()
