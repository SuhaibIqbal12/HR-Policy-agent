"""Wires all the components together into one ready - to - use - agent.

This is the single entry point that main.py (CLI) and app.py(Streamlit)
both calll . Each step is handled by its own small module"""



from hr_assistant import config
from hr_assistant.agent import create_hr_agent
from hr_assistant.document_loader import load_document
from hr_assistant.llm import get_llm
from hr_assistant.spiltter import split_into_chunks
from hr_assistant.tools import create_search_tool
from hr_assistant.vector_store import(
    build_vector_store,
    get_retriever,
    load_vector_store,
    save_vector_store,
    vector_store_exists,

)

def build_vector_store_for_document(file_path: str=config.DATA_FILE_PATH):
    """load + split+embed the document, reusing a saved index if we have one."""

    if vector_store_exists():#we have a vector store if yes dircetly load it
        print("Found a saved vector store  , building one from scratch...")
        return load_vector_store()
    print("No saved vector store found, building one from scratch...")##if thi exists it will never run the below code it will directly load the vector store


    documents=load_document(file_path)
    chunks=split_into_chunks(documents)
    print(f"loaded '{file_path}' and split it into {len(chunks)} chunks.")


    #now once all chunking and document loading is done from above we will

    vector_store=build_vector_store(chunks)
    save_vector_store(vector_store)
    print("vector store built and saved to disk for next time.")
    return vector_store

# data retreival    
    
def build_hr_assistant(file_path: str = config.DATA_FILE_PATH):
    """Build the full RAG agent, ready to answer questions."""
    #logger.info("Building HR assistant...")
    config.check_api_keys()
    #check_langsmith_tracing()

    vector_store = build_vector_store_for_document(file_path)
    retriever = get_retriever(vector_store)
    search_tool = create_search_tool(retriever)

    llm = get_llm()
    agent = create_hr_agent(llm, [search_tool])

    #logger.info("HR assistant is ready to take questions")
    return agent


def ask(agent, question: str) -> str:
    """Ask the agent a question and
    return its final answer as plain text."""
    response=agent.invoke({"messages": [{"role": "user", "content": question}]})
    return response["messages"][-1].content# here we are using -1 to ge correct ai response instead of diff answers
    