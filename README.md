# 🍕 GOminos Pizza Local Review AI Agent

A Local AI-powered Restaurant Review Question Answering System built using **LangChain**, **Ollama**, **ChromaDB**, and **Streamlit**.

This project demonstrates a complete Retrieval-Augmented Generation (RAG) workflow using locally running Large Language Models (LLMs) and vector embeddings to answer user questions based on restaurant review data.

---

# 🚀 Features

* Fully local AI execution
* Streamlit web interface
* Retrieval-Augmented Generation (RAG)
* Semantic similarity search
* Chroma vector database integration
* Ollama local LLM inference
* CSV-based review ingestion pipeline
* Context-aware restaurant review question answering

---

# 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* Ollama
* ChromaDB
* Pandas

---

# 📸 Application Overview

The application allows users to:

1. Ask natural language questions about restaurant reviews
2. Retrieve semantically relevant customer reviews
3. Generate contextual AI-powered answers locally using Llama 3

Example Questions:

* "Is the pizza quantity worth the money?"
* "What do customers say about service quality?"
* "Are there complaints about delivery?"
* "Which menu items are most appreciated?"

---

# ⚠️ Important Note

This application works **only in a local environment**.

The project requires:

* Ollama installed locally
* Local AI models downloaded
* Python dependencies installed
* Local vector database generation

This project is **not cloud-hosted** and will not work directly through GitHub Pages or static deployment platforms.

---

# 🧠 Models Used

## LLM Model

* `llama3`

## Embedding Model

* `mxbai-embed-large`

Both models run locally through Ollama.

---

# 📂 Project Structure

```bash id="jlwm1s"
gominos-local-rag-agent/
│
├── app.py
├── llm.py
├── vector.py
├── restaurant_reviews.csv
├── requirements.txt
├── README.md
├── chroma_db/
└── .gitignore
```

---

# ⚙️ How It Works

## 1. Data Loading

Restaurant reviews are loaded from a CSV dataset using Pandas.

## 2. Embedding Generation

Each review is converted into vector embeddings using the `mxbai-embed-large` embedding model.

## 3. Vector Database Storage

Embeddings are stored inside ChromaDB for semantic retrieval.

## 4. Retrieval Pipeline

Relevant reviews are retrieved based on user query similarity.

## 5. AI Response Generation

Retrieved context is passed into the `llama3` model using LangChain prompt templates to generate answers.

---

# ▶️ Installation

## Clone Repository

```bash id="jlwm84"
git clone https://github.com/gokulcodes10/gominos-local-rag-agent.git
cd gominos-local-rag-agent
```

---

# 🐍 Create Virtual Environment

## Linux / Mac

```bash id="6f5c9o"
python3 -m venv venv
source venv/bin/activate
```

## Windows

```bash id="5jjlwm"
python -m venv venv
venv\Scripts\activate
```

---

# 📦 Install Dependencies

```bash id="jlwm4s"
pip install -r requirements.txt
```

---

# 🧠 Install Ollama

Download and install Ollama:

https://ollama.com/

---

# 📥 Download Required Models

```bash id="jlwmr0"
ollama pull llama3
ollama pull mxbai-embed-large
```

---

# ▶️ Run the Application

```bash id="jlwm4p"
streamlit run app.py
```

Application will typically run at:

```text id="jlwm5t"
http://localhost:8501
```

---

# ⚠️ Hardware Requirements

Running local LLMs requires sufficient RAM.

Recommended:

* Minimum: 8 GB RAM
* Recommended: 16 GB RAM

Lower-memory systems may encounter model loading failures depending on selected models.

---

# 📖 Learning Outcomes

This project explores:

* Retrieval-Augmented Generation (RAG)
* Local LLM deployment
* Vector databases
* Embedding models
* Semantic search
* LangChain pipelines
* Streamlit AI applications

---

# 🔮 Future Improvements

* Chat history memory
* Multi-restaurant support
* CSV upload support
* Hybrid search
* Docker containerization
* Streaming responses
* Multi-model switching
* Advanced metadata filtering

---

# 👨‍💻 Author

Gokul Madhesh

AI/ML enthusiast exploring Local AI systems, Retrieval-Augmented Generation (RAG), and LLM application engineering.
