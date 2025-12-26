import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from knowledge.sources import CAREER_LINKS

load_dotenv()


VECTOR_PATH = "vector_db/career_faiss_index"


def fetch_clean_text(url):
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    return " ".join(text.split())


def build_vector_db():
    texts = []

    for link in CAREER_LINKS:
        try:
            print(f"Loading: {link}")
            texts.append(fetch_clean_text(link))
        except Exception as e:
            print(f"Failed to load {link}: {e}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    docs = splitter.create_documents(texts)

    embeddings = OpenAIEmbeddings()

    vectorstore = FAISS.from_documents(docs, embeddings)

    os.makedirs("vector_db", exist_ok=True)
    vectorstore.save_local(VECTOR_PATH)

    print("✅ Vector DB built successfully")


if __name__ == "__main__":
    build_vector_db()
