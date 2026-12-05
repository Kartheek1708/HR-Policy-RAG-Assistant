import os
import streamlit as st

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

CORPUS_PATH = "zyro-dynamics-hr-corpus"

@st.cache_resource
def initialize_rag():

    # Document Loading
    loader = PyPDFDirectoryLoader(CORPUS_PATH)
    documents = loader.load()
    print(f"Loaded {len(documents)} documents")

    # Chunking
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks")

    # Embeddings
    embeddings_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Embeddings done!")

    # Vector Database
    vectorstores = FAISS.from_documents(chunks, embeddings_model)

    # Retrieval
    retriever = vectorstores.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5}
     )

    # Groq LLM
    llm_model = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.7,
        max_tokens=500
    )

    print("RAG components initialized!")

    return retriever, llm_model


retriever, llm_model = initialize_rag()


# Guardrail
GUARDRAIL_PROMPT = ChatPromptTemplate.from_template("""
You are a scope classifier for an HR assistant.

Decide whether the following question is related to
company HR policies or internal HR topics.

Respond with exactly one word:
IN_SCOPE or OUT_OF_SCOPE.

Question: {question}
""")

REFUSAL_MESSAGE = (
    "I'm an HR assistant and can only help with questions about company HR "
    "policies (leave, reimbursement, code of conduct, etc.). I don't have "
    "information to answer that question."
)


QUERY_REWRITE_PROMPT = ChatPromptTemplate.from_template("""
You are a query rewriting assistant for an HR policy chatbot.

Convert the user's question into a short search query
using important keywords from HR policy documents.

Rules:
- Preserve the original meaning.
- Do not add unnecessary words.
- Do not add phrases like "per employee".
- For leave questions, use the leave type, its abbreviation,
  and the phrase "annual entitlement".
- Keep the search query short and specific.
- Return only the rewritten query.

User Question: {question}
""")

# RAG Prompt
RAG_PROMPT = ChatPromptTemplate.from_template("""
You are an HR assistant.

Answer the question using ONLY the provided context.
If the answer is not available in the context, say:
"I don't have that information."

Context:
{context}

Question:
{question}
""")


def format_docs(docs):
    return ".\n\n".join(doc.page_content for doc in docs)


def rag_chain(question: str):

    # Step 1: Rewrite user query
    rewrite_chain = QUERY_REWRITE_PROMPT | llm_model | StrOutputParser()

    rewritten_query = rewrite_chain.invoke({
        "question": question
    }).strip()

    print("Original Query:", question)
    print("Rewritten Query:", rewritten_query)

    # Step 2: Retrieve relevant documents
    docs = retriever.invoke(rewritten_query)

    # Step 3: Prepare context
    context = format_docs(docs)

    # Step 4: Generate answer
    chain = RAG_PROMPT | llm_model | StrOutputParser()

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return {
        "answer": answer,
        "sources": docs
    }

def ask_bot(question: str):

    guardrail_chain = GUARDRAIL_PROMPT | llm_model | StrOutputParser()

    verdict = guardrail_chain.invoke(
        {"question": question}
    ).strip().upper()

    if verdict == "OUT_OF_SCOPE":
        return {
            "answer": REFUSAL_MESSAGE,
            "sources": []
        }

    return rag_chain(question)