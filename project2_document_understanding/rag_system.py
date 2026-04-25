from langchain.llms import OpenAI
from langchain.chains import RetrievalQA
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings

def setup_rag():
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.load_local('faiss_index', embeddings)
    llm = OpenAI(temperature=0)
    qa_chain = RetrievalQA.from_chain_type(llm, retriever=vectorstore.as_retriever())
    return qa_chain

def query_documents(query, qa_chain):
    result = qa_chain.run(query)
    return result

if __name__ == "__main__":
    qa = setup_rag()
    answer = query_documents("What is the owner's manual for C-Class?", qa)
    print(answer)