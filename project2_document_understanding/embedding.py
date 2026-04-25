from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS

def create_embeddings(texts):
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_texts(texts, embeddings)
    return vectorstore

if __name__ == "__main__":
    # texts from splits
    vectorstore = create_embeddings(texts)
    vectorstore.save_local('faiss_index')