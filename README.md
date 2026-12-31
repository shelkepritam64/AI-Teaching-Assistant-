# 🎓 CWH AI Teaching Assistant

An AI-powered bilingual teaching assistant that helps students learn backend development concepts through intelligent question answering using recorded lecture content.

## 📌 Project Overview

CWH AI Teaching Assistant is a Retrieval-Augmented Generation (RAG) based application that allows students to ask questions about backend development and receive relevant, context-aware answers from recorded educational lectures.

The system processes English and Hindi lecture content, converts it into searchable text, generates semantic embeddings, and retrieves relevant lecture segments to generate answers using a locally running Large Language Model.

## 🎯 Problem Statement

Students often spend considerable time searching through long recorded lectures to find explanations of specific technical topics.

Finding the exact lecture, understanding the relevant timestamp, and revisiting the required content can be time-consuming.

This project aims to simplify the learning process by providing an AI-powered assistant that can search lecture content and generate answers based on the available educational material.

## 💡 Proposed Solution

The CWH AI Teaching Assistant provides:

- Natural-language question answering.
- Support for Hindi and English queries.
- Semantic search across recorded lectures.
- Context-aware answers using lecture content.
- Relevant lecture names and timestamps.
- Locally running LLM integration for answer generation.

## ✨ Key Features

- **Bilingual Support:** Works with English and Hindi lecture content.
- **Semantic Search:** Finds relevant lecture segments based on meaning rather than exact keyword matching.
- **RAG Architecture:** Combines information retrieval with LLM-based answer generation.
- **Vector Database:** Uses ChromaDB to store and search lecture embeddings.
- **Local LLM:** Uses Ollama with the Qwen 2.5 3B model.
- **Lecture References:** Provides relevant lecture names and timestamps.
- **Interactive Frontend:** Allows students to ask questions through a simple chat interface.
- **FastAPI Backend:** Provides an API endpoint for question answering.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Sentence Transformers | Text embeddings |
| MiniLM-L12-v2 | Multilingual embedding model |
| ChromaDB | Vector database |
| Ollama | Local LLM execution |
| Qwen 2.5 3B | Answer generation |
| FastAPI | Backend API |
| HTML, CSS, JavaScript | Frontend |
| Jupyter Notebook | Data processing and experimentation |

## 🏗️ System Architecture

```text
Recorded Lecture Videos / Audio
             |
             v
     Audio Transcription
             |
             v
   English and Hindi Text
             |
             v
       Text Cleaning
             |
             v
       Text Chunking
             |
             v
     Embedding Generation
             |
             v
       ChromaDB Storage
             |
             v
       Student Question
             |
             v
     Semantic Retrieval
             |
             v
   Relevant Lecture Context
             |
             v
      Ollama + Qwen 2.5
             |
             v
     Contextual AI Answer
             |
             v
        Frontend UI
```

## ⚙️ How It Works

1. **Lecture Processing:** Recorded lecture audio is converted into text.
2. **Text Cleaning:** Transcribed content is cleaned and organized.
3. **Chunking:** Lecture transcripts are divided into smaller text segments.
4. **Embedding Generation:** Sentence Transformers converts text chunks into numerical vectors.
5. **Vector Storage:** Generated embeddings and associated metadata are stored in ChromaDB.
6. **Question Processing:** Students submit questions through the frontend.
7. **Semantic Retrieval:** The system retrieves the most relevant lecture segments.
8. **Answer Generation:** Retrieved context is passed to the Qwen model through Ollama.
9. **Response Display:** The frontend displays the generated answer along with relevant lecture references and timestamps.

## 📂 Project Structure

```text
CWH_AI_Teaching_Assistant/
│
├── frontend/                 # User interface
├── scripts/                  # Supporting scripts
├── main.py                   # FastAPI application
├── rag_pipeline.py           # RAG pipeline
├── retrieval.py              # Semantic retrieval
├── convert.py                # Data conversion
├── test_ollama.py            # Ollama testing
├── CWH_Bilingual_Transcription.ipynb
├── requirements.txt          # Python dependencies
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CWH_AI_Teaching_Assistant
```

### 2. Create a virtual environment

```powershell
python -m venv cwh_ai
```

Activate it:

```powershell
.\cwh_ai\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/

Pull the required model:

```powershell
ollama pull qwen2.5:3b
```

### 5. Prepare project data

Place the lecture transcripts and required project data in their respective directories.

Generate the text chunks, embeddings, and ChromaDB collection using the project's data-processing pipeline.

### 6. Run the application

Start the FastAPI backend using the appropriate command for your main.py configuration.

For example:

```powershell
uvicorn main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

Run the frontend according to its project configuration.

## 🎓 How This Project Helps Students

- Reduces the time spent searching through lengthy lectures.
- Helps students understand technical concepts through natural-language questions.
- Makes educational content easier to access.
- Supports bilingual learning.
- Helps students revisit important lecture explanations.
- Provides lecture references for further learning.

## 🔮 Future Improvements

- Voice-based question answering.
- Improved multilingual language detection.
- Conversation history and personalized learning.
- Student authentication and progress tracking.
- Deployment on a cloud platform.
- Improved answer evaluation and retrieval accuracy.
- Support for additional subjects and lecture collections.

## 👨‍💻 Author

**Pritam Shelke**

B.Tech – Artificial Intelligence and Data Science

Pune Institute of Computer Technology (PICT), Pune

## 📄 License

This project is intended for educational and learning purposes.

