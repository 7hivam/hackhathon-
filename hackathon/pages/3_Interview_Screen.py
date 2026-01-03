import streamlit as st
import time
import utils.styles as styles
from utils.gemini_utils import generate_interview_question, evaluate_answer
import pandas as pd

st.set_page_config(page_title="AI Interview", page_icon="🎙️", layout="wide")
styles.theme_toggle_header()

# Check Config
if 'interview_config' not in st.session_state:
    st.warning("Please configure your interview first.")
    st.switch_page("pages/2_Interview_Setup.py")

# Initialization
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'start_time' not in st.session_state or st.session_state.start_time is None:
    st.session_state.start_time = time.time()
if 'current_question' not in st.session_state:
    st.session_state.current_question = None
if 'difficulty_level' not in st.session_state:
    st.session_state.difficulty_level = "Beginner"

config = st.session_state.interview_config
cv_text = st.session_state.cv_text if 'cv_text' in st.session_state else "No CV provided."

# Sidebar Info
with st.sidebar:
    st.header("Interview Progress")
    elapsed_time = int(time.time() - st.session_state.start_time)
    mins, secs = divmod(elapsed_time, 60)
    st.metric("Time Elapsed", f"{mins:02d}:{secs:02d}")
    
    total_time = config['duration'] * 60
    progress = min(elapsed_time / total_time, 1.0)
    st.progress(progress)
    
    if elapsed_time >= total_time:
        st.error("⏳ Time is up! The interview has ended.")
        st.session_state.end_time = time.time()
        time.sleep(2)
        st.switch_page("pages/4_Results_Analysis.py")
    
    st.markdown("### Current Settings")
    st.caption(f"**Role:** {config['job_role']}")
    st.caption(f"**Persona:** {config['persona']}")
    st.caption(f"**Difficulty:** {st.session_state.difficulty_level}")
    
    if st.button("End Interview", type="primary"):
        st.session_state.end_time = time.time()
        st.switch_page("pages/4_Results_Analysis.py")

# Main Interface
st.title("🎙️ AI Interview Session")

# Generate First Question if None
if st.session_state.current_question is None and len(st.session_state.chat_history) == 0:
    with st.spinner("Interviewer is preparing the first question..."):
        system_prompt = f"""
        You are a highly experienced interviewer for a {config['persona']} company. 
        You are interviewing a candidate for the role of {config['job_role']} ({config['experience_level']}).
        Candidate's background verified from CV: {cv_text[:500]}... (truncated).
        
        Focus areas: {', '.join(config['focus_areas'])}.
        Your goal is to assess their fit, technical skills, and problem-solving ability.
        Ask one question at a time. Be professional but challenging.
        Start with an introduction and the first question.
        """
        st.session_state.system_prompt = system_prompt
        q1 = generate_interview_question([], system_prompt, st.session_state.difficulty_level)
        st.session_state.current_question = q1
        st.session_state.chat_history.append({"role": "assistant", "content": q1})

# Display Chat History
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if user_input := st.chat_input("Type your answer here..."):
    # Display User Message
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    
    # Analyze Answer
    with st.status("Evaluating answer...", expanded=True) as status:
        evaluation = evaluate_answer(st.session_state.current_question, user_input)
        status.update(label="Answer Evaluated", state="complete", expanded=False)
        
        # Display Results appropriately
        if "error" in evaluation:
            st.error(f"Error: {evaluation['error']}")
        else:
            st.markdown(f"**💡 Feedback:** {evaluation.get('feedback', 'No feedback provided.')}")
            if 'score_explanation' in evaluation:
                 st.info(f"**Why this score?** {evaluation['score_explanation']}")

            st.caption("🔒 *Scores are generated using skill-based analysis, not personal attributes.*")
            
        # Store Evaluation
        if 'evaluations' not in st.session_state:
            st.session_state.evaluations = []
        
        # Only append if no error
        if "error" not in evaluation:
            st.session_state.evaluations.append({
                "question": st.session_state.current_question,
                "answer": user_input,
                "evaluation": evaluation
            })
    
    # Generate Next Question
    with st.spinner("Generating next question..."):
        # Adaptive Difficulty Logic
        if "error" not in evaluation:
            ts = evaluation.get('technical_score', 0)
            cs = evaluation.get('communication_score', 0)
            ps = evaluation.get('problem_solving_score', 0)
            avg_score = (ts + cs + ps) / 3
            
            if avg_score >= 8.5: # Harder threshold to advance
                 if st.session_state.difficulty_level == "Beginner":
                     st.session_state.difficulty_level = "Intermediate"
                     st.toast("🔥 Level Up! Advancing to Intermediate Difficulty.")
                 elif st.session_state.difficulty_level == "Intermediate":
                     st.session_state.difficulty_level = "Advanced"
                     st.toast("🚀 Expert Mode! Advancing to Advanced Difficulty.")
        
        next_q = generate_interview_question(st.session_state.chat_history, st.session_state.system_prompt, st.session_state.difficulty_level)
        st.session_state.current_question = next_q
        st.session_state.chat_history.append({"role": "assistant", "content": next_q})
        st.rerun()
