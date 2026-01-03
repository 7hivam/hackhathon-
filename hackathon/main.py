import streamlit as st
import utils.styles as styles
from utils.data_manager import get_stats

st.set_page_config(
    page_title="AI Interviewer Pro",
    page_icon="🤖",
    layout="wide"
)

# Apply Custom Theme
styles.theme_toggle_header()

# Session State Initialization
if 'session_id' not in st.session_state:
    st.session_state.session_id = None
if 'cv_data' not in st.session_state:
    st.session_state.cv_data = None

# Hero Section
st.title("🚀 AI Interviewer Pro")
st.markdown("### Master Your Interview Skills with Google Gemini")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    Welcome to the most advanced AI-powered interview preparation platform.
    Upload your CV, select a persona, and get real-time feedback designed to help you land your dream job.
    
    #### ✨ Key Features
    - **📄 Smart Resume Analysis**: Instant skill extraction
    - **🎭 Dynamic Personas**: Practice with Tech Giants, Startups, or Corporate styles
    - **💡 Real-time AI Feedback**: Detailed scoring on every answer
    - **📊 Comprehensive Analytics**: Visualization of your strengths and weaknesses
    """)
    
    if st.button("Start New Interview", type="primary"):
        st.switch_page("pages/1_Upload_CV.py")

with col2:
    # Stats Dashboard
    stats = get_stats()
    st.markdown("### 📈 Platform Insights")
    
    st.metric(label="Total Interviews Conducted", value=stats['total_interviews'])
    c1, c2 = st.columns(2)
    c1.metric(label="Average Score", value=f"{stats['avg_score']}/10")
    c2.metric(label="Top Score", value=f"{stats['highest_score']}/10")
    
    st.info("Ready to improve your score? Start a session now!")

# Footer
st.markdown("---")
st.markdown("Powered by **Google Gemini 1.5 Flash** | Built with Streamlit")

st.caption("🔒 **Privacy Notice**: All interviews are confidential. Candidate data is processed securely and not shared with third parties.")
