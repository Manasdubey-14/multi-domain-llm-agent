import chromadb
from chromadb.config import Settings

client = chromadb.Client(Settings(anonymized_telemetry=False))
collections = {}


def get_collection(name: str):
    if name in collections:
        return collections[name]
    col = client.get_or_create_collection(name)
    collections[name] = col
    return col


def add_documents(domain: str, texts: list, ids: list = None):
    col = get_collection(domain)
    if ids is None:
        ids = [f"{domain}_{i}" for i in range(len(texts))]
    col.add(documents=texts, ids=ids)


def query(domain: str, query_text: str, n: int = 3):
    col = get_collection(domain)
    res = col.query(query_texts=[query_text], n_results=n)
    return res.get("documents", [[]])[0]