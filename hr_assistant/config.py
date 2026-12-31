""""ALL setiings for the app live here, in one place."""

import os
from dotenv import load_dotenv
load_dotenv() # it will read the env file 


# ENV VAR / Secret
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
JINA_API_KEY=os.getenv("JINA_API_KEY")


#DEFINE PATH-DATA AND VECTOR STORE PATHS
DATA_FILE_PATH=os.path.join("data","hr_policy.txt")

## VECTOR STORES 3 TYPES

#IN MEMORY
#PERSISTENT MEMORY- VECTORES IN A FOLDER WE STORES LIKE OMCE U INGEST  100GB OF DATA U STORE IT
#CLOUD MEMORY
VECTOR_STORE_PATH=os.path.join("data", "faiss_index")

##MODELS 
##LLM AND EMBEDDINGS MODEL

LLM_MODEL_NAME="openai/gpt-oss-20b"
EMBEDDING_MODEL_NAME="jina-embeddings-v2-base-en"

##CHUNK / TEXT SPLITTING CONFIG

CHUNK_SIZE=500
CHUNK_OVERLAP=60

#RETRIVAL RESULTS
TOP_K_RESULTS = 3

#SYSTEM INSTRUCTIONS

SYSTEM_PROMPT = (
    """You are an Professional HR assistant. Always use the search_hr_policy tool to look up facts before answering.
 If the answer isn't in the search results, '
 'say you don't k instead of guessing"""
)

def check_api_keys() -> None:##if api key is not present it will raise error
    """Stop early with a clear message if a required API key is missing."""
    if not GROQ_API_KEY:
        raise ValueError("Missing GROQ_API_KEY. Please add it to your .env file.")
    if not JINA_API_KEY:
        raise ValueError("Missing JINA_API_KEY. Please add it to your .env file.")
    