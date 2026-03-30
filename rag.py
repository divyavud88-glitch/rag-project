import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.memory import ConversationBufferMemory
from langchain.tools import tool
from langchain.agents import initialize_agent, AgentType
import os

load_dotenv()
print("Environment loaded")

# ---------------------------
# 1. LOAD & BUILD RAG
# ---------------------------
DATA_PATH = "data"

docs = []
for file in os.listdir(DATA_PATH):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join(DATA_PATH, file))
        docs.extend(loader.load())

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splits = splitter.split_documents(docs)

embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(splits, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

# ---------------------------
# 2. LLM
# ---------------------------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# ---------------------------
# 3. TOOL 1: RAG SEARCH
# ---------------------------
@tool
def agri_rag_search(query: str) -> str:
    """Use this for Indian agriculture related questions."""
    
    docs = retriever.invoke(query)
    
    if not docs:
        return "No relevant information found in provided documents."
    
    context = ""
    sources = set()
    
    for doc in docs:
        context += doc.page_content + "\n\n"
        sources.add(doc.metadata.get("source", "Unknown"))
    
    prompt = f"""
    Answer ONLY using the context below.

    If insufficient info, say you don't know.

    Context:
    {context}

    Question:
    {query}
    """
    
    answer = llm.invoke(prompt).content
    
    return f"{answer}\n\nSources: {', '.join(sources)}"


# ---------------------------
# 4. TOOL 2: TAVILY SEARCH
# ---------------------------
tavily = TavilySearchResults(max_results=3)

@tool
def web_search(query: str) -> str:
    """Use this for recent events, news, or general knowledge."""
    
    results = tavily.invoke(query)
    
    context = ""
    sources = []
    
    for i, r in enumerate(results, 1):
        context += f"{r.get('content', '')}\n\n"
        sources.append(r.get("url", ""))
    
    prompt = f"""
    Answer the question based on the web results.

    Context:
    {context}

    Question:
    {query}
    """
    
    answer = llm.invoke(prompt).content
    
    return f"{answer}\n\nSources: {', '.join(sources)}"

# --------------------------
# Memory
# --------------------------
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True,
    output_key="output"
)

# ---------------------------
# 5. AGENT SETUP
# ---------------------------
tools = [agri_rag_search, web_search]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    memory=memory,
    verbose=True
)

# ---------------------------
# 6. CHAT LOOP
# ---------------------------
if __name__ == "__main__":
    print("Hybrid AI Assistant (RAG + Web) 🚀\n")

    while True:
        q = input("You: ").strip()
        if q.lower() in ["exit", "quit"]:
            break
        
        response = agent.invoke({"input": q})
        print("\nAI:", response["output"])