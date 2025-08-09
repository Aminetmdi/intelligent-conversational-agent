# ============================================================
# Intelligent Conversational Agent
# Developed by Mohammad Amin Etemadi
# MSc Thesis Project - Natural Language Processing
# ============================================================

import streamlit as st
from transformers import pipeline
import re

# ------------------------------------------------------------
# Load Model (Cached for Performance)
# ------------------------------------------------------------
@st.cache_resource
def load_language_model(model_name="google/flan-t5-small"):
    """
    Load a HuggingFace transformer model for text generation.
    """
    return pipeline("text2text-generation", model=model_name)

# ------------------------------------------------------------
# Clean and Prepare User Input
# ------------------------------------------------------------
def prepare_message(user_text: str) -> str:
    """
    Preprocess the user message: remove extra spaces and unwanted characters.
    """
    text = user_text.strip()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s.,?!]', '', text)  # Keep only common punctuation
    return text

# ------------------------------------------------------------
# Streamlit Page Settings
# ------------------------------------------------------------
st.set_page_config(
    page_title="Intelligent Conversational Agent",
    page_icon="💬",
    layout="centered"
)

st.markdown(
    "<h1 style='text-align: center; color: #2E8B57;'>Intelligent Conversational Agent</h1>",
    unsafe_allow_html=True
)
st.caption("Developed by Mohammad Amin Etemadi – MSc Thesis Project")

st.write(
    "This application demonstrates a conversational agent built using transformer-based NLP models. "
    "It can understand natural language input and generate meaningful responses."
)

# ------------------------------------------------------------
# Sidebar Configuration
# ------------------------------------------------------------
st.sidebar.header("Model Settings")
model_choice = st.sidebar.selectbox(
    "Choose a Model",
    ["google/flan-t5-small", "google/flan-t5-base"]
)
max_length = st.sidebar.slider(
    "Maximum Response Length",
    min_value=50,
    max_value=300,
    value=180,
    step=10
)
temperature = st.sidebar.slider(
    "Creativity Level",
    min_value=0.1,
    max_value=1.5,
    value=0.9,
    step=0.1
)

# Load model if not already loaded or changed
if 'model' not in st.session_state or st.session_state.model_choice != model_choice:
    st.session_state.model = load_language_model(model_choice)
    st.session_state.model_choice = model_choice

# Conversation history
if 'history' not in st.session_state:
    st.session_state.history = []

# ------------------------------------------------------------
# Chat Input Form
# ------------------------------------------------------------
with st.form("chat_form", clear_on_submit=True):
    user_message = st.text_input("Enter your message:", "")
    submitted = st.form_submit_button("Send")

if submitted and user_message:
    clean_message = prepare_message(user_message)

    # Create context from last few messages
    conversation_context = ""
    for turn in st.session_state.history[-5:]:  # last 5 exchanges
        conversation_context += f"User: {turn['user']}\nAssistant: {turn['bot']}\n"
    conversation_context += f"User: {clean_message}\nAssistant:"

    with st.spinner("Processing..."):
        output = st.session_state.model(
            conversation_context,
            max_length=max_length,
            temperature=temperature,
            top_k=50,
            top_p=0.9,
            do_sample=True,
            num_return_sequences=1,
            repetition_penalty=1.8,    # Prevent repetitive loops
            no_repeat_ngram_size=3     # Avoid repeating 3-word sequences
        )
        bot_response = output[0]['generated_text'].strip()

    # Save conversation turn
    st.session_state.history.append({"user": clean_message, "bot": bot_response})

# ------------------------------------------------------------
# Display Chat History (Dark Mode Friendly)
# ------------------------------------------------------------
st.markdown("### Conversation")
for turn in reversed(st.session_state.history):
    st.markdown(
        f"""
        <div style='
            background-color:#2c2c2c; 
            color:#ffffff; 
            padding:10px; 
            border-radius:10px; 
            margin-bottom:5px;'>
            <b>You:</b> {turn['user']}<br>
            <b>Agent:</b> {turn['bot']}
        </div>
        """,
        unsafe_allow_html=True
    )

# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------
st.markdown("""
---
**Project Info:**  
This project was developed by Mohammad Amin Etemadi as part of a Master's thesis, focusing on conversational AI and natural language understanding.
""")
