import chromadb
from src.core.config import settings

class ChromaClient:
    def __init__(self):
        self.client = chromadb.HttpClient(
            host=settings.CHROMA_HOST,
            port=settings.CHROMA_PORT
        )

    def get_or_create_collection(self, name: str):
        return self.client.get_or_create_collection(name=name)

chroma_client = ChromaClient()
