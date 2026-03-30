Built an agentic AI chatbot that dynamically combines internal document retrieval 
and real-time web search to deliver accurate, context-aware responses.

# 🤖 Hybrid RAG Chatbot (LangChain + OpenAI + Tavily)

An advanced **AI-powered chatbot** that combines:

* 📄 **RAG (Retrieval-Augmented Generation)** using Indian Agriculture documents
* 🌐 **Web Search** using Tavily API
* 🧠 **Conversational Memory** for follow-up questions
* 🧩 **Agent-based reasoning** using LangChain

This system intelligently decides whether to use internal knowledge (documents) or external web search to provide accurate answers.

---

## 🚀 Features

* ✅ Hybrid AI system (RAG + Web Search)
* ✅ Conversational chatbot with memory
* ✅ Source attribution for answers
* ✅ Intelligent tool selection using LangChain Agents
* ✅ Supports follow-up questions (context-aware)
* ✅ Modular and extensible design

---

## 🧠 How It Works

1. **Document Processing (RAG)**

   * Loads PDF documents
   * Splits into chunks
   * Converts into embeddings
   * Stores in FAISS vector database

2. **Retriever**

   * Finds relevant document chunks for queries

3. **Agent System**

   * Uses LangChain Agent to decide:

     * 📄 Use RAG (docs)
     * 🌐 Use Web Search (Tavily)

4. **Memory**

   * Maintains conversation history
   * Handles follow-up queries

---

## 🛠️ Tech Stack

* Python 3.10
* LangChain
* OpenAI (GPT-4o-mini, Embeddings)
* FAISS (Vector Database)
* Tavily API (Web Search)
* PyPDF (Document Loader)

---

## 📂 Project Structure

```
RAGImp/
│── data/                 # PDF documents
│── rag.py                # Main chatbot script
│── .env                  # API keys (not committed)
│── requirements.txt      # Dependencies
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

### 2️⃣ Create virtual environment

```bash
python -m venv .venv310
.\.venv310\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add API Keys

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_key
TAVILY_API_KEY=your_tavily_key
```

---

### 5️⃣ Run the chatbot

```bash
python rag.py
```

---

## 💬 Example Usage

```
You: What are indian agriculture challenges?
AI: [Answer from documents]

You: How do you analyse the future of agriculture in india?
AI: [Uses web search + updated info]

You: Is that going to be good income source for people?
AI: [Uses memory for context]
```

---

## 🎯 Key Highlights

* Combines **structured knowledge (RAG)** with **real-time web data**
* Demonstrates **agentic AI design**
* Implements **context-aware conversations**
* Designed for **real-world use cases**

---

## ⚠️ Notes

* This system prioritizes indian agriculture related queries
* Falls back to web search for general or recent queries
* Rejects insufficient data gracefully

