import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

# Configure API
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

model_name = "gemini-flash-latest"

def get_model():
    return genai.GenerativeModel(model_name)

def analyze_cv(text):
    """Analyzes CV text using Gemini to extract structured info."""
    model = get_model()
    prompt = f"""
    Analyze this CV and extract skills, work experience, education, and certifications. 
    Format the output as structured JSON.
    
    CV Text:
    {text}
    """
    try:
        response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
        return json.loads(response.text)
    except Exception as e:
        print(f"Gemini API Error: {e}")
        if 'response' in locals():
            # print(f"Raw Response: {response.text}") # SECURE: Do not log PII
            pass
        return {"error": str(e), "raw_response": response.text if 'response' in locals() else ""}

def generate_interview_question(history, system_prompt, difficulty="Beginner"):
    """Generates the next interview question based on history and difficulty."""
    model = get_model()
    # Construct chat history for Gemini
    chat = model.start_chat(history=[])
    
    # Send system prompt as first message if possible, or context
    # Gemini 1.5 supports system instructions, but for simple compat:
    full_context = system_prompt + f"\n\nCurrent Difficulty Level: {difficulty}\n(Adjust complexity accordingly)\n\nConversation History:\n" 
    for msg in history:
        full_context += f"{msg['role']}: {msg['content']}\n"
    full_context += "Interviewer: (Generate next question)"
    
    response = model.generate_content(full_context)
    return response.text

def evaluate_answer(question, answer):
    """Evaluates the candidate's answer."""
    model = get_model()
    prompt = f"""
    Evaluate this answer: {answer} 
    to the question: {question}. 
    
    CRITICAL FAIRNESS INSTRUCTIONS:
    - Evaluate ONLY on skills, clarity, logic, and technical relevance.
    - Ignore accent, regional dialect, or non-standard grammar if meaning is clear.
    - Be gender-neutral and bias-free.
    
    Output Requirements:
    - Rate on: Technical Accuracy (0-10), Communication (0-10), Problem Solving (0-10), Relevance (0-10).
    - Provide a "Why this score?" explanation for the scores.
    - Provide brief feedback.
    
    Return as JSON format with keys: 
    technical_score, communication_score, problem_solving_score, relevance_score, 
    feedback, score_explanation (string explaining the rationale).
    """
    try:
        response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
        return json.loads(response.text)
    except Exception as e:
         return {"error": str(e)}

def generate_final_feedback(conversation_history):
    model = get_model()
    conversation_str = json.dumps(conversation_history)
    prompt = f"""
    Based on this complete interview conversation: {conversation_str}, 
    provide detailed analysis including: 
    - Overall performance summary
    - Top 3 strengths with examples
    - Top 3 areas for improvement with specific suggestions
    
    CRITICAL: Generate a "Personalized Skill Development Plan".
    For each weakness identified, map it to:
    1. A specific learning topic.
    2. A practical exercise or practice recommendation (e.g. "Mock interviews + STAR method").
    
    Return as JSON with keys: 
    overall_performance_summary, 
    top_3_strengths (list of strings), 
    top_3_areas_for_improvement (list of strings), 
    personalized_recommendations (list of strings),
    skill_development_plan (list of objects with keys: weakness, learning_topic, practice_recommendation)
    """
    try:
        response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
        return json.loads(response.text)
    except Exception as e:
         return {"error": str(e)}
