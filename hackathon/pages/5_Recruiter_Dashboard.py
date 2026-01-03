import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import utils.styles as styles
from utils.data_manager import load_data

st.set_page_config(page_title="Recruiter Dashboard", page_icon="👥", layout="wide")
styles.theme_toggle_header()

st.title("👥 Recruiter & Hiring Manager Dashboard")
st.markdown("### Talent Analytics & Candidate Comparison")

df = load_data()

if df.empty:
    st.info("No interview data available yet.")
    st.stop()

# --- Top Level Metrics ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Interviews", len(df))
col2.metric("Unique Candidates", df['candidate_name'].nunique())
col3.metric("Avg Technical Score", f"{df['technical_score'].mean():.1f}")
col4.metric("Avg Comm Score", f"{df['communication_score'].mean():.1f}")

st.markdown("---")

# --- Filters ---
c1, c2 = st.columns(2)
with c1:
    role_filter = st.multiselect("Filter by Role", options=df['role'].unique(), default=df['role'].unique())
with c2:
    start_date = st.date_input("Filter by Date", value=pd.to_datetime(df['date']).min())

filtered_df = df[df['role'].isin(role_filter)]
filtered_df['date'] = pd.to_datetime(filtered_df['date'])
filtered_df = filtered_df[filtered_df['date'].dt.date >= start_date]

# --- Candidate Comparison Table ---
st.subheader("📋 Candidate Leaderboard")

def get_status(score):
    if score >= 8: return "🌟 Top 10% (Hire)"
    if score >= 6: return "✅ Consider"
    return "❌ Needs Training"

filtered_df['Status'] = filtered_df['total_score'].apply(get_status)

st.dataframe(
    filtered_df[['candidate_name', 'role', 'date', 'total_score', 'technical_score', 'communication_score', 'Status']],
    use_container_width=True,
    column_config={
        "total_score": st.column_config.ProgressColumn("Overall Score", min_value=0, max_value=10, format="%.1f"),
        "technical_score": st.column_config.NumberColumn("Tech Score", format="%.1f"),
        "communication_score": st.column_config.NumberColumn("Comm Score", format="%.1f"),
    }
)

# --- Charts ---
c1, c2 = st.columns(2)

with c1:
    st.subheader("🔥 Skill Heatmap")
    # Pivot for heatmap: Candidate vs Skill Categories
    # We'll melt the dataframe to have Skill Type and Score
    features = ['technical_score', 'communication_score', 'problem_solving_score']
    heatmap_data = filtered_df.melt(id_vars=['candidate_name'], value_vars=features, var_name='Skill', value_name='Score')
    
    fig_heat = px.density_heatmap(
        heatmap_data, 
        x='Skill', 
        y='candidate_name', 
        z='Score', 
        text_auto=True,
        color_continuous_scale='Viridis',
        range_color=[0, 10]
    )
    st.plotly_chart(fig_heat, use_container_width=True)

with c2:
    st.subheader("📈 Organization Impacts")
    # Bubble chart: Tech vs Comm, size = Total Score
    fig_bubble = px.scatter(
        filtered_df,
        x='technical_score',
        y='communication_score',
        size='total_score',
        color='role',
        hover_name='candidate_name',
        size_max=30,
        title="Technical vs Communication Capabilities"
    )
    # Add quadrants
    fig_bubble.add_hline(y=5, line_dash="dash", line_color="grey")
    fig_bubble.add_vline(x=5, line_dash="dash", line_color="grey")
    st.plotly_chart(fig_bubble, use_container_width=True)

# --- Human Capital Metrics (Req #6) ---
st.subheader("🏢 Human Capital Insights")
m1, m2, m3 = st.columns(3)

# Simple readiness proxy
readiness_score = len(filtered_df[filtered_df['total_score'] >= 7]) / len(filtered_df) * 100 if len(filtered_df) > 0 else 0
employability_index = filtered_df['total_score'].mean() * 10 # Scale to 0-100

m1.metric("Interview Readiness Score", f"{readiness_score:.1f}%", help="% of candidates scoring > 7/10")
m2.metric("Employability Index", f"{employability_index:.1f}", help="Aggregate score scaled to 100")
m3.metric("Talent Pool Size", len(filtered_df))

# --- Export ---
st.markdown("### 📥 Export Reports")
csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button(
    "Download Candidate Data (CSV)",
    data=csv,
    file_name="candidate_report.csv",
    mime="text/csv",
    type="primary"
)
