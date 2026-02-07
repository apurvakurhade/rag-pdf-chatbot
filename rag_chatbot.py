from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline

print("Loading PDF...")

# Load PDF
loader = PyPDFLoader("sample.pdf")
documents = loader.load()

print("Creating embeddings (first run may take time)...")

# Create embeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Store in vector DB
db = FAISS.from_documents(documents, embeddings)

print("Loading local LLM...")

# Local LLM
pipe = pipeline(
    "text-generation",
    model="google/flan-t5-base",
    max_new_tokens=512,
    temperature=0.3
)

llm = HuggingFacePipeline(pipeline=pipe)

print("\n✅ RAG Chatbot Ready! Type 'exit' to stop.\n")

# Chat loop
while True:
    query = input("Ask a question: ")

    if query.lower() == "exit":
        print("Goodbye 👋")
        break

    docs = db.similarity_search(query, k=3)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer the question based ONLY on the context below.

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    print("\nAnswer:\n", response)
    print("-" * 50)
