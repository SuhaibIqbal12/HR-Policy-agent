"""Step 4:Store chunk embeddings in FAISS so we cann search them later."""


import os

from langchain_community.vectorstores import FAISS

from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model


# build_vector_store using FAISS this function will comvert text into numbers

def build_vector_store(chunks):
    """Embeded every chunk and build
    a searching FAISS index in memory."""
    embeddings_model=get_embeddings_model()
    return FAISS.from_documents(chunks, embeddings_model)


##saving   vector, store which u created above
def save_vector_store(vector_store, path: str = config.VECTOR_STORE_PATH) -> None: ## take path from config  AND IF U DONT FINDNANYTHING RETURN NONE
    """Save the FAISS index to disk so
    we dont have to rebuild every time"""
    vector_store.save_local(path)


    ##Now load the vector_store

def load_vector_store(path:str=config.VECTOR_STORE_PATH):#loading

    """lOAD A previously saved FAISS index to disk"""

    embeddings_model=get_embeddings_model() #for loading we need embedding modle so we are using it

    #allow_dangerous_deserialiation is safe here because we only load
    # an index that this same app created and saved.

    return FAISS.load_local(path,embeddings_model,allow_dangerous_deserialization=True) #load local our llm needs it this line means if there is any warnings etc ignore it and import it it neeed 3 things for loaidng
###once we save our data it becoms file and FAISSS is return securely tells dont load anytihing from anywhere just load from file.



##now if we didnt have vector store only we have to write logiic for that also so that  our applicayion doesnt break


def vector_store_exists(path:str=config.VECTOR_STORE_PATH) -> bool:##checking the  vector storage

    """Check if the faiss INDEX IS already exists ON DISK."""
    return os.path.exists(os.path.join(path, "index.faiss"))


##GET reriever--> it will be used by our ai agent for checking vector results and retun top 3 results=TOP_K_RESULTS From config.py



def get_retriever(vector_store,k:int=config.TOP_K_RESULTS):

    """Turn a vector into a retriever
    that returns the top-k matching chunks""" 

    return vector_store.as_retriever(search_kwargs={"k":k})