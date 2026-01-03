import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_manager import load_data
import utils.styles as styles

st.set_page_config(page_title="Dashboard", page_icon="📈", layout="wide")
styles.theme_toggle_header()

st.title("📈 Performance Dashboard")
st.markdown("Track your progress over time.")

df = load_data()

if df.empty:
    st.info("No interview history found. Complete an interview to see stats!")
else:
    # Top Stats
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Interviews", len(df))
    c2.metric("Average Score", f"{df['total_score'].mean():.1f}")
    c3.metric("Best Score", f"{df['total_score'].max():.1f}")
    c4.metric("Latest Score", f"{df.iloc[-1]['total_score']:.1f}")
    
    # Trend Chart
    st.subheader("Generic Score Progression")
    fig = px.line(df, x=df.index, y='total_score', markers=True, title='Overall Score Trend')
    st.plotly_chart(fig, use_container_width=True)
    
    # Category Breakdown
    st.subheader("Category Performance Breakdown")
    # Melt dataframe for group bar chart
    score_cols = ['technical_score', 'communication_score', 'problem_solving_score']
    df_melt = df.melt(id_vars=['date'], value_vars=score_cols, var_name='Category', value_name='Score')
    
    fig2 = px.bar(df_melt, x='date', y='Score', color='Category', barmode='group')
    st.plotly_chart(fig2, use_container_width=True)
    
    # History Table
    st.subheader("Interview History")
    st.dataframe(
        df[['date', 'role', 'total_score', 'technical_score', 'communication_score', 'problem_solving_score']],
        use_container_width=True
    )
    
    if st.button("Clear History"):
        # Not implementing delete for safety, but would go here
        st.warning("Feature to clear history not implemented in this demo.")
