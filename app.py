import json
from pathlib import Path

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="FAQ AI Chatbot", page_icon="💬")
st.title("💬 FAQ Chatbot")
st.caption("Ask a question and the chatbot will find the most similar FAQ using NLP.")

FAQ_FILE = Path(__file__).with_name("faqs.json")


@st.cache_data
def load_faqs():
    with FAQ_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


faqs = load_faqs()
questions = [item["question"] for item in faqs]
vectorizer = TfidfVectorizer(
    lowercase=True, stop_words="english", ngram_range=(1, 2)
)
question_matrix = vectorizer.fit_transform(questions)

if "chat" not in st.session_state:
    st.session_state.chat = []


def get_answer(user_question: str):
    cleaned = user_question.strip()
    if not cleaned:
        return "Please type a question.", 0.0

    user_vector = vectorizer.transform([cleaned])
    scores = cosine_similarity(user_vector, question_matrix)[0]
    best_index = int(scores.argmax())
    best_score = float(scores[best_index])

    if best_score < 0.12:
        return (
            "Sorry, I could not find a close match. "
            "Please rephrase your question or contact support.",
            best_score,
        )

    return faqs[best_index]["answer"], best_score


for item in st.session_state.chat:
    with st.chat_message(item["role"]):
        st.write(item["content"])

prompt = st.chat_input("Ask something about AI, Python, NLP...")
if prompt:
    st.session_state.chat.append({"role": "user", "content": prompt})
    answer, confidence = get_answer(prompt)
    st.session_state.chat.append({"role": "assistant", "content": answer})
    st.rerun()

with st.sidebar:
    st.subheader("How it works")
    st.write("1. Preprocess the question using the vectorizer.")
    st.write("2. Convert FAQ questions into TF-IDF vectors.")
    st.write("3. Compare the user's question using cosine similarity.")
    st.write("4. Return the closest answer if it passes the threshold.")
    st.divider()
    st.write(f"Knowledge base: **{len(faqs)} FAQs**")
    if st.button("Clear chat"):
        st.session_state.chat = []
        st.rerun()

st.divider()
st.caption("To customize the chatbot, edit faqs.json and add your own question-answer pairs.")
st.caption("CodeAlpha AI Task 2 • FAQ Chatbot")
