""" we are starting with data ingestion Step 1  here we will write the logic for reading the data from the folder."""


from langchain_community.document_loaders import TextLoader
from hr_assistant import config

def load_document(file_path: str = config.DATA_FILE_PATH):
    """Load a .txt" file and return it as a list of Langchain Document objects."""
    loader = TextLoader(file_path, encoding="utf-8")

    return loader.load()