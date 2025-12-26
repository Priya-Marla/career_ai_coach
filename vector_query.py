from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS

VECTOR_PATH = "vector_db/career_faiss_index"

embeddings = OpenAIEmbeddings()
vectorstore = FAISS.load_local(
    VECTOR_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)


def get_career_knowledge(query, k=3):
    docs = vectorstore.similarity_search(query, k=k)
    return "\n".join([doc.page_content for doc in docs])
