
# HR Policy Assistant | Agentic RAG

## 🚀 Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://hr-policy-agent-idkgtqvxxlbm9h7prfwcuf.streamlit.app/)

[Try the HR Policy Assistant](https://hr-policy-agent-idkgtqvxxlbm9h7prfwcuf.streamlit.app/)


![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)
![FAISS](https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-In_Development-orange?style=for-the-badge)

## Overview

HR Policy Assistant is an AI-powered conversational application built using Retrieval-Augmented Generation (RAG) and agent-based workflows.

The application enables employees to ask questions about organizational HR policies using natural language and receive context-aware responses grounded in internal policy documents.

Instead of relying solely on an LLM's pre-trained knowledge, the system retrieves relevant information from a vector store before generating responses, helping improve accuracy and reduce hallucinations.

## Problem Statement

Employees often spend considerable time searching through lengthy HR policy documents to find answers to common workplace questions.

This project addresses that problem by providing a conversational interface that simplifies access to organizational knowledge and reduces repetitive HR queries.

## Key Features

- Natural language question answering
- Retrieval-Augmented Generation (RAG)
- Agent-based document retrieval
- Semantic similarity search using FAISS
- Jina embedding integration
- Groq-powered LLM inference
- Tool calling using LangChain
- Local vector store persistence
- Interactive Streamlit interface
- Modular Python architecture
- Environment-based API key management

## System Architecture

```mermaid
flowchart TD
    A[HR Policy Document] --> B[Document Loader]
    B --> C[Text Splitting]
    C --> D[Jina Embeddings]
    D --> E[(FAISS Vector Store)]
    F[User Query] --> G[LangChain Agent]
    G --> H[HR Policy Search Tool]
    H --> E
    E --> I[Relevant Policy Chunks]
    I --> G
    G --> J[Groq LLM]
    J --> K[Context-Aware Response]
    K --> L[Streamlit Interface]
```

## How It Works

### 1. Document Ingestion

HR policy documents are loaded into the application using LangChain document loaders.

### 2. Text Chunking

The documents are divided into smaller, overlapping text chunks to improve retrieval efficiency and preserve contextual information.

### 3. Embedding Generation

Text chunks are converted into numerical vector representations using an embedding model.

### 4. Vector Storage

The generated embeddings are indexed and stored locally using FAISS for efficient semantic similarity search.

### 5. Information Retrieval

When a user submits a question, the agent can invoke the HR policy search tool to retrieve relevant document chunks.

### 6. Response Generation

The retrieved information is provided to the LLM through the agent workflow to generate a context-aware answer.

### 7. User Interface

Users interact with the application through a Streamlit-based conversational interface.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | LLM orchestration and agent workflows |
| Groq | LLM inference |
| Jina AI | Text embeddings |
| FAISS | Vector indexing and semantic search |
| Streamlit | Interactive web interface |
| Python-dotenv | Environment variable management |
| Jupyter Notebook | Experimentation and prototyping |
| uv | Environment and dependency management |
| Git & GitHub | Version control |

## Project Structure

```text
HR-Policy-agent/
│
├── data/
│   ├── hr_policy.txt
│   └── faiss_index/
│
├── hr_assistant/
│
├── app.py
├── rag.py
├── rag.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python
- Git
- Groq API key
- Jina AI API key

### 1. Clone the Repository

```bash
git clone https://github.com/SuhaibIqbal12/HR-Policy-agent.git
cd HR-Policy-agent
```

### 2. Install uv

```bash
pip install uv
```

### 3. Create a Virtual Environment

```bash
python -m uv venv ragappenv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\ragappenv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source ragappenv/bin/activate
```

### 5. Install Dependencies

```bash
python -m uv pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory of the project.

```env
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key
```

API keys can be obtained from:

- Groq Console: https://console.groq.com/
- Jina AI: https://jina.ai/

**Security Note:** Never commit your `.env` file or API credentials to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## Example Queries

The assistant is designed to answer questions such as:

- How many annual leave days are employees entitled to?
- What is the company's sick leave policy?
- Can unused annual leave be carried forward?
- When is a medical certificate required?
- What happens if an employee works on a public holiday?
- How early should employees submit leave requests?

## Use Cases

- Employee self-service assistance
- Internal HR knowledge management
- Organizational policy discovery
- Employee onboarding support
- Reduction of repetitive HR queries

## Security Considerations

- API credentials are managed using environment variables.
- Sensitive configuration files should be excluded from version control.
- Responses should be grounded in available policy documents.
- The assistant is intended for informational purposes and does not replace official HR decisions.

## Future Enhancements

- [ ] Qdrant Cloud vector database integration
- [ ] FastAPI backend integration
- [ ] PDF and multi-document support
- [ ] Multimodal RAG for tables, images and charts
- [ ] Hybrid search and document reranking
- [ ] Source citations and retrieval transparency
- [ ] Input and output safety guardrails
- [ ] Prompt injection detection
- [ ] LangSmith tracing and observability
- [ ] RAG evaluation and automated testing
- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Cloud deployment

## Project Status

This project is under active development, with a focus on building a modular, reliable and scalable AI-powered knowledge retrieval system.

The long-term objective is to extend the application into an enterprise-oriented HR knowledge assistant with improved retrieval, security, evaluation and deployment capabilities.

## Acknowledgements

This project was developed as a hands-on implementation of Retrieval-Augmented Generation and AI agent workflows.

Learning reference:

- [Basic RAG - d-hackmt](https://github.com/d-hackmt/Basic-Rag)
- [LangChain Documentation](https://docs.langchain.com/)
- [Groq Documentation](https://console.groq.com/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)

## Author

**Mohammed Suhaib Iqbal**

AI Engineering | Generative AI | Agentic AI | Python

- GitHub: [SuhaibIqbal12](https://github.com/SuhaibIqbal12)
- Portfolio: [Suhaib Iqbal](https://suhaib-proof-lab.vercel.app/)
- 
