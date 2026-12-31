"""Step 6 connect to the LLM(the brain of the assistant)"""


from langchain_groq import ChatGroq

from hr_assistant import config


def get_llm():
    """Return a groq chat model . reads GROQ_APi_KEY from the envirnment."""


    return ChatGroq(model=config.LLM_MODEL_NAME,temperature=0)