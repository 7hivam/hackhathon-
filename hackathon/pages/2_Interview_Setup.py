import streamlit as st
import utils.styles as styles

st.set_page_config(page_title="Interview Setup", page_icon="⚙️")
styles.theme_toggle_header()

if 'cv_data' not in st.session_state or not st.session_state.cv_data:
    st.warning("Please upload your CV first.")
    if st.button("Go to Upload"):
        st.switch_page("pages/1_Upload_CV.py")
    st.stop()

st.title("⚙️ Configure Your Interview")
st.markdown("Customize your interview session to match your target role.")

with st.form("setup_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Target Role Details")
        job_role = st.selectbox(
            "Job Role",
            ["Software Engineer", "Data Scientist", "Product Manager", "Business Analyst", "Marketing Manager", "Other"]
        )
        if job_role == "Other":
            job_role = st.text_input("Specify Job Role")
            
        experience_level = st.radio(
            "Experience Level",
            ["Entry-level (0-2 years)", "Mid-level (3-5 years)", "Senior (5+ years)"],
            horizontal=True
        )
        
        duration = st.slider("Interview Duration (minutes)", 1, 60, 15, step=1)

    with col2:
        st.subheader("Interviewer Persona")
        persona_options = {
            "Tech Giant (Google/Microsoft style)": "Focus on algorithms, system design, scalability, and optimization. High bar for technical accuracy.",
            "Startup (Fast-paced)": "Focus on versatility, shipping features fast, pragmatic solutions, and culture fit.",
            "Traditional Corporate": "Focus on structured processes, enterprise experience, stability, and behavioral questions.",
            "Consulting Firm": "Focus on case studies, analytical thinking, structured communication, and business acumen.",
            "Financial Services": "Focus on detail orientation, risk management, regulations, and high-performance systems."
        }
        selected_persona = st.selectbox("Select Company Culture", list(persona_options.keys()))
        st.info(f"**Persona Description:** {persona_options[selected_persona]}")

    st.subheader("Focus Areas")
    focus_areas = st.multiselect(
        "Select topics to test (Max 3 recommended)",
        ["Technical Skills", "System Design", "Problem Solving", "Behavioral/Leadership", "Communication", "Culture Fit"],
        default=["Technical Skills", "Problem Solving"]
    )
    
    submitted = st.form_submit_button("Start Interview 🚀")

if submitted:
    # Save Configuration to Session State
    st.session_state.interview_config = {
        "job_role": job_role,
        "experience_level": experience_level,
        "duration": duration,
        "persona": selected_persona,
        "persona_desc": persona_options[selected_persona],
        "focus_areas": focus_areas
    }
    
    # Initialize basic chat history
    st.session_state.chat_history = []
    st.session_state.questions_asked = 0
    st.session_state.start_time = None
    
    st.success("Configuration Saved! Starting Interview...")
    st.switch_page("pages/3_Interview_Screen.py")
