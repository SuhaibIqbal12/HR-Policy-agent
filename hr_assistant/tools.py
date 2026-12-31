'''Step5: wrap the retriever as a tool the agent can call'''

from langchain.tools import tool #here tool mens method that converts any  pyhton function to a langchain tool
def create_search_tool(retriever):
    """return a ttool function that searches the HR policy document."""

    @tool ## here this converts entire def function into a tool
    

    def search_hr_policy(question:str) ->str:
        """Search the HR Policy document for information about leave , work from home,
        probation,notice period, reimbursement, code of conduct, holidays, or exit process"""
        matching_chunks=retriever.invoke(question)
        return "\n\n".join(chunk.page_content for chunk in matching_chunks)# it will retrive all matching chunks


    return search_hr_policy