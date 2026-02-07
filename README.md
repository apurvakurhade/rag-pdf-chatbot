# 🤖 RAG-Based PDF Chatbot

An AI-powered chatbot that allows users to ask questions directly from PDF documents using **Retrieval-Augmented Generation (RAG)**.
The system retrieves relevant information from the document and generates accurate, context-aware responses using a local Large Language Model (LLM).

---

## 🚀 Features

- 📄 Chat with any PDF
- 🧠 Context-aware answers using semantic search
- 🔎 Vector search powered by embeddings
- 💻 Runs locally (no paid APIs required)
- ⚡ Fast and efficient retrieval

---

## 🧠 Tech Stack

- **Python**
- **LangChain**
- **FAISS (Vector Database)**
- **HuggingFace Transformers**
- **Sentence Transformers**

---

## ⚙️ How It Works

1. Load PDF documents
2. Convert text into embeddings
3. Store embeddings inside FAISS
4. Retrieve relevant chunks based on the query
5. Generate grounded answers using a local LLM

---

## ▶️ Run Locally

Install dependencies:

```
pip install -r requirements.txt
```

Run the chatbot:

```
python rag_chatbot.py
```

---

## 🎯 Use Cases

- Student study assistant
- Research paper exploration
- Knowledge base chatbot
- Document search automation

---

## ⭐ Future Improvements

- Web-based chat interface
- Multi-document support
- Conversation memory
- Cloud deployment

---

✅ Built as part of an AI engineering learning project.
