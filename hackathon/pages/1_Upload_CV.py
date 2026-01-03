import streamlit as st
from utils.resume_parser import extract_text
from utils.gemini_utils import analyze_cv
import utils.styles as styles
import json

st.set_page_config(page_title="Upload CV", page_icon="📄")
styles.theme_toggle_header()

st.title("📄 Upload Your CV")
st.markdown("Let's analyze your background to tailor the interview questions.")

uploaded_file = st.file_uploader("Choose a PDF or DOCX file", type=['pdf', 'docx'])
candidate_name = st.text_input("Enter your Full Name", value="Candidate")
if candidate_name:
    st.session_state.candidate_name = candidate_name

if uploaded_file is not None:
    with st.spinner("Extracting text and analyzing..."):
        # 1. Extract Text
        text = extract_text(uploaded_file)
        
        # 2. Analyze with Gemini
        if text and len(text) > 50:
            analysis = analyze_cv(text)
            
            if "error" not in analysis:
                st.session_state.cv_text = text
                st.session_state.cv_data = analysis
                st.success("CV Processed Successfully!")
                
                # Display Parsed Data
                with st.expander("View Extracted Profile", expanded=True):
                    st.json(analysis)
                
                # Next Step
                col1, col2 = st.columns([3, 1])
                with col2:
                    if st.button("Proceed to Setup ->", type="primary"):
                        st.switch_page("pages/2_Interview_Setup.py")
            else:
                st.error("Could not analyze CV with AI. Please try again.")
                st.error(analysis.get("error"))
        else:
            st.warning("Could not extract sufficient text from the file.")

with st.sidebar:
    st.markdown("### 📝 Instructions")
    st.markdown("1. Upload your resume in PDF or DOCX format.")
    st.markdown("2. The AI will extract your skills and experience.")
    st.markdown("3. Confirm the details and move to setup.")
