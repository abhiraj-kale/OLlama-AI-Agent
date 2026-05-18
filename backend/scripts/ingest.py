import os
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

def process_folder(folder_path):
    # 1. Explicitly use the SAME 768-dimension model as main.py
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    
    all_chunks = []
    
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            print(f"Loading and chunking: {file}...")
            loader = PyMuPDFLoader(os.path.join(folder_path, file))
            docs = loader.load()
            chunks = splitter.split_documents(docs)
            all_chunks.extend(chunks)
            
    if all_chunks:
        print("Generating math vectors (this might take a moment on your GPU)...")
        # 2. Use LangChain's Chroma wrapper to build the database consistently
        Chroma.from_documents(
            documents=all_chunks,
            embedding=embeddings,
            persist_directory="./ghost_memory",
            collection_name="private_docs"
        )
        print("✓ Done! Your documents are now in 768-dimension local memory.")
    else:
        print("No PDFs found in source_docs folder.")

if __name__ == "__main__":
    process_folder("./source_docs")