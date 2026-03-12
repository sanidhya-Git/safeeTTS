import chromadb

client = chromadb.Client()

collection = client.create_collection("safee_memory")

def save_memory(text):

    collection.add(
        documents=[text],
        ids=[str(hash(text))]
    )

def search_memory(query):

    result = collection.query(
        query_texts=[query],
        n_results=3
    )

    return result["documents"]