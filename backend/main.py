import os
from crewai import Agent, Task, Crew, Process
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Any

# 1. Connect to local memory (Ensure this matches your ingest.py settings)
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma(
    persist_directory="./ghost_memory", 
    embedding_function=embeddings, 
    collection_name="private_docs"
)

# 2. Define a flexible Schema and Tool Class
# Using 'Any' and dictionary cleaning helps smaller models like Llama 3.2 
# communicate with the tool without formatting errors.
class PDFSearchSchema(BaseModel):
    query: Any = Field(description="The search string to look for.")

class PDFSearchTool(BaseTool):
    name: str = "LocalDocumentSearch"
    description: str = "Search the local PDF database for technical details on RNA splicing."
    args_schema: type[BaseModel] = PDFSearchSchema

    def _run(self, query: Any) -> str:
        # Clean up the messy input from the LLM if it sends a dictionary
        if isinstance(query, dict):
            query = query.get('query', query.get('content', str(query)))
        
        # Force it to be a clean string
        safe_query = str(query).strip().strip("'").strip('"')
        
        print(f"\n[DEBUG] Running search for: {safe_query}\n")
        
        # Run the similarity search against the vector DB
        docs = vectorstore.similarity_search(safe_query, k=3)
        return "\n\n".join([doc.page_content for doc in docs])

# Initialize the tool instance
rag_tool = PDFSearchTool()

# 3. Define Agents
researcher = Agent(
    role='Lead Research Specialist',
    # Goal tweaked to encourage a technical summary once found
    goal='Search documents and provide a detailed technical summary of the branch point selection mechanism. Stop once you have the facts.',
    backstory='You specialize in deep-dive technical analysis of research papers and molecular biology.',
    tools=[rag_tool],
    llm="ollama/llama3.2",
    verbose=True,
    max_iter=3 # Prevents infinite search loops
)

auditor = Agent(
    role='Technical Compliance Auditor',
    goal='Take the Research Specialist\'s findings and format them into a professional, human-readable report.',
    backstory='You are a scientific editor. You ensure information is clear and presented as a readable document.',
    # We remove the rag_tool from the auditor to force it to use the researcher's output
    llm="ollama/llama3.2",
    verbose=True,
    max_iter=3,
    allow_delegation=False
)

# 4. Define Tasks
research_task = Task(
    description='Search the PDF for "branch point selection mechanism" and summarize the biochemical steps involved.',
    expected_output='A technical 3-paragraph summary of how branch points are selected in RNA splicing.',
    agent=researcher
)

audit_task = Task(
    description='''Review the technical summary provided by the researcher. 
    Transform any raw data into a polished, executive-style report in clear English.
    Ensure no JSON or code snippets remain in the final text.''',
    expected_output='A final, polished research report ready for publication.',
    agent=auditor,
    context=[research_task] # This passes the Researcher's work to the Auditor
)

# 5. Kickoff
if __name__ == "__main__":
    print("\n### Starting Sovereign AI Agentic Audit ###\n")
    
    crew = Crew(
        agents=[researcher, auditor],
        tasks=[research_task, audit_task],
        process=Process.sequential
    )
    
    result = crew.kickoff()
    
    print("\n\n########################")
    print("## FINAL AUDITED REPORT ##")
    print("########################\n")
    print(result)