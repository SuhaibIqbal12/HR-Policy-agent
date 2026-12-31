"""Step2 for data ingestion pipeline : chop the document into small , searchable chunks"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from hr_assistant import config

def split_into_chunks(documents):
    """
    Split documnets into small overlapping chunks
    """

    text_spiltter = RecursiveCharacterTextSplitter(
        chunk_size = config.CHUNK_SIZE,
        chunk_overlap = config.CHUNK_OVERLAP
    )

    return text_spiltter.split_documents(documents)