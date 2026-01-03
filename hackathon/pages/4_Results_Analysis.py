import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import utils.styles as styles
from utils.gemini_utils import generate_final_feedback
from utils.data_manager import save_interview
import json
from fpdf import FPDF
import base64

st.set_page_config(page_title="Interview Analysis", page_icon="📊", layout="wide")
styles.theme_toggle_header()

if 'evaluations' not in st.session_state or not st.session_state.evaluations:
    st.warning("No interview data found. Please complete an interview first.")
    if st.button("Go Home"):
        st.switch_page("main.py")
    st.stop()

st.title("📊 Interview Analysis & Feedback")
st.balloons()

# --- Process Data ---
evals = st.session_state.evaluations
df = pd.DataFrame([e['evaluation'] for e in evals])

# Clean scores (ensure they are numbers)
for col in ['technical_score', 'communication_score', 'problem_solving_score', 'relevance_score']:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

avg_scores = df[['technical_score', 'communication_score', 'problem_solving_score', 'relevance_score']].mean()
overall_score = avg_scores.mean()

# Save to History (if not already saved this session)
if 'saved_to_history' not in st.session_state:
    interview_record = {
        "date": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M"),
        "role": st.session_state.interview_config.get('job_role', 'Unknown'),
        "total_score": round(overall_score, 1),
        "technical_score": round(avg_scores['technical_score'], 1),
        "communication_score": round(avg_scores['communication_score'], 1),
        "problem_solving_score": round(avg_scores['problem_solving_score'], 1),
        "candidate_name": st.session_state.get('candidate_name', 'Unknown Candidate')
    }
    save_interview(interview_record)
    st.session_state.saved_to_history = True

# --- Display Scores ---
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.metric("Overall Interview Score", f"{overall_score:.1f}/10", delta="Final Rating")

# --- Charts ---
c1, c2 = st.columns(2)

with c1:
    st.subheader("Score Breakdown")
    fig_bar = px.bar(
        x=avg_scores.index, 
        y=avg_scores.values,
        labels={'x': 'Category', 'y': 'Score'},
        color=avg_scores.values,
        color_continuous_scale='Blues'
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with c2:
    st.subheader("Skill Radar")
    fig_radar = go.Figure(data=go.Scatterpolar(
        r=avg_scores.values,
        theta=['Technical', 'Communication', 'Problem Solving', 'Relevance'],
        fill='toself'
    ))
    fig_radar.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 10])))
    st.plotly_chart(fig_radar, use_container_width=True)

# --- Detailed Feedback ---
st.subheader("🤖 AI Feedback Report")

if 'feedback_report' not in st.session_state:
    with st.spinner("Generating comprehensive feedback..."):
        # Construct simplified history for feedback gen
        history_for_feedback = []
        for i, e in enumerate(evals):
            history_for_feedback.append({
                "question": e['question'],
                "answer": e['answer'],
                "score": e['evaluation']
            })
        st.session_state.feedback_report = generate_final_feedback(history_for_feedback)

report = st.session_state.feedback_report

if "error" not in report:
    st.info(f"**Summary:** {report.get('overall_performance_summary', 'N/A')}")
    
    col_str, col_weak = st.columns(2)
    with col_str:
        st.success("### 💪 Strengths")
        for s in report.get('top_3_strengths', []):
            st.write(f"- {s}")
            
    with col_weak:
        st.error("### 🎯 Areas for Improvement")
        for w in report.get('top_3_areas_for_improvement', []):
            st.write(f"- {w}")
            
    st.subheader("💡 Personalized Recommendations")
    for rec in report.get('personalized_recommendations', []):
        st.info(f"• {rec}")
        
    # --- Skill Development Plan ---
    if 'skill_development_plan' in report:
        st.markdown("### 📚 Personalized Skill Development Plan")
        plan_data = report['skill_development_plan']
        if isinstance(plan_data, list) and len(plan_data) > 0:
            for item in plan_data:
                with st.expander(f"🎯 Improve: {item.get('weakness', 'Skill')}"):
                    st.write(f"**📖 Learning Topic:** {item.get('learning_topic', 'N/A')}")
                    st.write(f"**🛠️ Practice:** {item.get('practice_recommendation', 'N/A')}")
        else:
            st.caption("No specific plan generated.")
else:
    st.error("Could not generate detailed feedback.")

# --- Question by Question Breakdown ---
with st.expander("📝 View Detailed Answer Analysis"):
    for i, e in enumerate(evals):
        st.markdown(f"**Q{i+1}: {e['question']}**")
        st.caption(f"Your Answer: {e['answer']}")
        st.write(f"Scores: Tech: {e['evaluation'].get('technical_score')}, Comm: {e['evaluation'].get('communication_score')}")
        st.write(f"Feedback: {e['evaluation'].get('feedback')}")
        st.markdown("---")

# --- Download Report ---
def create_pdf(report_data, stats):
    def clean_text(text):
        if not isinstance(text, str): return str(text)
        # Replace common smart quotes and excessive whitespaces
        replacements = {
            '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
            '\u2013': '-', '\u2014': '-'
        }
        for k, v in replacements.items():
            text = text.replace(k, v)
        # Force encode to latin-1 to strip remaining unencodable chars
        return text.encode('latin-1', 'replace').decode('latin-1')

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Interview Report", ln=1, align="C")
    pdf.cell(200, 10, txt=f"Overall Score: {stats:.1f}/10", ln=1, align="C")
    
    pdf.ln(10)
    pdf.set_font("Arial", 'B', size=12)
    pdf.cell(0, 10, "Strengths:", ln=1)
    pdf.set_font("Arial", size=12)
    for s in report_data.get('top_3_strengths', []):
        pdf.cell(0, 10, f"- {clean_text(s)}", ln=1)
        
    pdf.ln(5)
    pdf.set_font("Arial", 'B', size=12)
    pdf.cell(0, 10, "Improvements:", ln=1)
    pdf.set_font("Arial", size=12)
    for w in report_data.get('top_3_areas_for_improvement', []):
        pdf.cell(0, 10, f"- {clean_text(w)}", ln=1)
        
    return pdf.output(dest="S").encode("latin-1", "replace")

if "error" not in report:
    pdf_bytes = create_pdf(report, overall_score)
    st.download_button(
        label="Download Full Report (PDF)",
        data=pdf_bytes,
        file_name="interview_report.pdf",
        mime="application/pdf"
    )

if st.button("Schedule Another Interview"):
    # Clear session state for new interview
    for key in ['chat_history', 'current_question', 'evaluations', 'feedback_report', 'saved_to_history']:
        if key in st.session_state:
            del st.session_state[key]
    st.switch_page("pages/2_Interview_Setup.py")
