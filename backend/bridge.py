from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any
import uvicorn

# Import your existing CrewAI logic
from crewai import Agent, Task, Crew
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

app = FastAPI()

# Connect to your existing ghost_memory
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma(
    persist_directory="./ghost_memory", 
    embedding_function=embeddings, 
    collection_name="private_docs"
)

class CommandRequest(BaseModel):
    prompt: str

@app.post("/ask")
async def handle_command(request: CommandRequest):
    try:
        # Define a generic desktop agent
        assistant = Agent(
            role='Desktop Assistant',
            goal='Execute or plan desktop tasks based on: ' + request.prompt,
            backstory='You are a helpful, local AI assistant.',
            llm="ollama/llama3.2:1b",
            verbose="True"
        )
        
        task = Task(
            description=request.prompt,
            expected_output='A clear, concise response or confirmation plan.',
            agent=assistant
        )
        
        crew = Crew(agents=[assistant], tasks=[task])
        result = crew.kickoff()
        
        return {"status": "success", "output": str(result)}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)