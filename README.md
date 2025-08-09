# Intelligent Conversational Agent  
**Author:** Mohammad Amin Etemadi  
**Technologies:** Python, Streamlit, HuggingFace Transformers, NLP  

---

## Project Overview  
The Intelligent Conversational Agent is a research-oriented chatbot implemented in Python, designed to demonstrate natural language understanding and generation using transformer-based models.  
This project was developed as part of a Master's degree portfolio, showcasing skills in Natural Language Processing (NLP), frontend-backend integration, and interactive web application deployment.  

The chatbot supports context-aware conversations, customizable creativity levels, and a clean dark-mode-friendly interface. It also includes mechanisms to prevent repetitive answers and improve the diversity of responses.  

---

## Objectives  
- Develop a functional chatbot capable of understanding and responding to user queries in natural language.  
- Implement state-of-the-art NLP models for text generation using the HuggingFace Transformers library.  
- Create an interactive and user-friendly interface using Streamlit.  
- Deploy the chatbot as an online application for public testing and academic evaluation.  

---

## System Architecture  
**Pipeline:**  
User Interface (Streamlit) → Input Preprocessing → NLP Model (HuggingFace Pipeline) → Response Generation → Display in UI  

### Overview  
This project implements a conversational agent using transformer-based NLP models.  
The workflow includes:  
- User Interface built with Streamlit.  
- Preprocessing of user input to remove extra spaces, unwanted characters, and prepare context.  
- Model Inference using HuggingFace transformer pipelines (Flan-T5 models).  
- Response Generation with controls for creativity, repetition penalty, and n-gram blocking to improve quality.  
- Display of responses in a dark-mode-friendly chat interface.  

---

## Features  
- Context-aware conversation (remembers the last few exchanges).  
- Adjustable creativity level via temperature control.  
- Prevention of repetitive or looping responses.  
- Clean and responsive interface compatible with dark mode.  
- Easy to switch between small and base Flan-T5 models.  

---

## Technologies Used  
- Python 3.9+  
- Streamlit  
- HuggingFace Transformers  
- Regex (re) for preprocessing  
- pip or pipenv for dependency management  

---

## Installation and Usage  
1. Clone the repository:  
```bash
git clone https://github.com/Aminetmdi/intelligent-conversational-agent.git
cd intelligent-conversational-agent
```  

2. Install dependencies:  
```bash
pip install -r requirements.txt
```  

3. Run the Streamlit application:  
```bash
streamlit run app.py
```  

4. Open the application in your browser (default: http://localhost:8501) and start chatting.  

---

## Project Info  
This project was developed by Mohammad Amin Etemadi as part of a Master's thesis, focusing on conversational AI and natural language understanding.
