# FAQ Chatbot

An interactive FAQ chatbot built with **Python**, **Streamlit**, and **scikit-learn**. It uses Natural Language Processing (NLP) techniques to compare a user's question with a small FAQ knowledge base and return the closest matching answer.

## Features
- Chat-style question and answer interface.
- TF-IDF vectorization of stored FAQ questions.
- Cosine similarity to find the closest question.
- Configurable similarity threshold.
- Editable FAQ knowledge base in `faqs.json`.
- Clear chat history.

## How It Works
1. Load questions and answers from `faqs.json`.
2. Convert the stored questions into TF-IDF vectors.
3. Convert each user question into a vector.
4. Compare vectors using cosine similarity.
5. Return the closest answer when its similarity score meets the threshold.

## Tech Stack
- Python
- Streamlit
- scikit-learn
- TF-IDF and cosine similarity

## Getting Started

1. Clone this repository:
   ```bash
   git clone https://github.com/SulaimanShah123/CodeAlpha_FAQ_Chatbot.git
   cd CodeAlpha_FAQ_Chatbot
   ```
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```
3. Install dependencies and launch:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Customize
Add or edit question-answer pairs in `faqs.json`. The similarity threshold is currently `0.12` in `app.py`; adjust it after testing your own FAQ dataset.

## Limitation
This is a retrieval-based FAQ chatbot, not a generative AI model. Its answers are limited to the information in the local FAQ file.

## Internship Project
CodeAlpha — Artificial Intelligence Virtual Internship, November 2026.
