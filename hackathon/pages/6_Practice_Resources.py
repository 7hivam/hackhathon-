import streamlit as st
import utils.styles as styles

st.set_page_config(page_title="Practice Resources", page_icon="📚", layout="wide")
styles.theme_toggle_header()

st.title("📚 Practice Resources")
st.markdown("Sharpen your skills with curated materials and guides.")

tab1, tab2, tab3, tab4 = st.tabs(["💡 Common Questions", "📝 Interview Tips", "🏢 Company Guides", "🎥 Video Resources"])

with tab1:
    st.header("Top Interview Questions")
    
    category = st.selectbox("Select Category", ["Behavioral", "Technical - General", "System Design", "Situational"])
    
    questions = {
        "Behavioral": [
            "Tell me about a time you failed.",
            "Describe a conflict you had with a coworker.",
            "What is your greatest strength and weakness?",
            "Why do you want to work here?"
        ],
        "Technical - General": [
            "Explain RESTful APIs.",
            "What is the difference between TCP and UDP?",
            "Explain Big O notation.",
            "How does Garbage Collection work?"
        ],
        "System Design": [
            "Design a URL shortener (like Bit.ly).",
            "Design a chat application (like WhatsApp).",
            "Design a notification system.",
            "How would you scale a database?"
        ],
        "Situational": [
            "What would you do if a deadline is missed?",
            "How do you handle a difficult client?",
            "Describe a time you had to learn something quickly."
        ]
    }
    
    for q in questions.get(category, []):
        with st.expander(q):
            st.write("Tip: Use the STAR method (Situation, Task, Action, Result) to answer this.")

    st.markdown("### 🔍 Search Question Bank")
    search_term = st.text_input("Search for a question...")
    if search_term:
        st.info("Search functionality typically connects to a larger database. (Demo)")

with tab2:
    st.header("💡 Best Practices")
    col1, col2 = st.columns(2)
    with col1:
        st.success("DOs")
        st.markdown("""
        - Research the company beforehand
        - Dress professionally
        - Ask questions at the end
        - Test your audio/video setup
        """)
    with col2:
        st.error("DON'Ts")
        st.markdown("""
        - Don't be late
        - Don't badmouth previous employers
        - Don't read from a script
        - Don't interrupt the interviewer
        """)

with tab3:
    st.header("🏢 Company Specific Guides")
    st.info("Download tailored guides for top tech companies.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Google_2015_logo.svg/368px-Google_2015_logo.svg.png", width=100)
        st.button("Download Google Guide", key="btn_google")
    with col2:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Microsoft_logo.svg/480px-Microsoft_logo.svg.png", width=100)
        st.button("Download Microsoft Guide", key="btn_ms")
    with col3:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Amazon_logo.svg/400px-Amazon_logo.svg.png", width=100)
        st.button("Download Amazon Guide", key="btn_amzn")

with tab4:
    st.header("🎥 Video Tutorials")
    
    c1, c2 = st.columns(2)
    with c1:
        st.video("https://www.youtube.com/watch?v=Visual_System_Design_Link") # Placeholder
        st.caption("System Design Interview Guide")
    with c2:
        st.video("https://www.youtube.com/watch?v=Behavioral_Link") # Placeholder
        st.caption("Mastering Behavioral Interviews")
