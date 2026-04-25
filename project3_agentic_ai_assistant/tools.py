from langchain.tools import Tool
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings

def search_knowledge_base(query):
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.load_local('kb_index', embeddings)
    docs = vectorstore.similarity_search(query, k=5)
    return '\n'.join([doc.page_content for doc in docs])

def check_order_status(order_id):
    # Placeholder
    return f"Order {order_id} status: Shipped"

tools = [
    Tool(name="KnowledgeBase", func=search_knowledge_base, description="Search technical documentation"),
    Tool(name="OrderStatus", func=check_order_status, description="Check order status")
]