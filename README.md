# 🤖 Zyro Dynamics HR Assistant

An AI-powered HR Policy Assistant built using Retrieval-Augmented Generation (RAG). It helps employees get answers to company HR-related questions using internal HR policy documents.

## 🚀 Features

- Answers questions about HR policies.
- Provides information about leave policies, compensation, benefits, and company guidelines.
- Retrieves relevant information from PDF documents.
- Displays source documents and page numbers.
- Uses an HR-focused guardrail to reject unrelated questions.
- Interactive chat interface built with Streamlit.

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- FAISS
- Hugging Face Sentence Transformers
- Groq LLM
- PyPDF

## ⚙️ How It Works

1. Loads HR policy PDF documents.
2. Extracts and splits document content into chunks.
3. Generates embeddings using Sentence Transformers.
4. Stores embeddings in a FAISS vector database.
5. Retrieves relevant information based on user questions.
6. Uses a Groq LLM to generate answers from retrieved context.
7. Displays answers with source document references.

## 📂 Project Structure

```text
Inteligence-RAG/
│
├── zyro-dynamics-hr-corpus/
│   └── HR Policy PDF Documents
│
├── app.py
├── rag_pipeline.py
├── requirements.txt
├── .gitignore
├── README.md
└── .env
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Inteligence-RAG
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

## 🎯 Example Questions

- How many casual leaves do employees get per year?
- Can I carry forward my casual leaves?
- How many earned leaves do employees get?
- Who is eligible for company benefits?

## 🔒 Responsible AI

The chatbot is designed to answer questions within the HR policy domain and reject unrelated questions.

## 👨‍💻 Author

Developed as a Generative AI and RAG-based project.

## 🚀 Live Demo

Try the deployed HR Policy RAG Assistant here:

🔗 **Live App:** https://hr-policy-rag-assistant-lecjthcpfvnodamxttbu6k.streamlit.app/

Ask questions about company HR policies and get answers with relevant document sources.

## 🛠️ Future Improvements

- Improve answer accuracy and retrieval performance.
- Add support for more HR policy documents.
- Enhance the chatbot interface and user experience.
- Implement conversation history for better interactions.
