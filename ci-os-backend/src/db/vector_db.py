import weaviate
from src.core.config import settings

class VectorDBClient:
    def __init__(self):
        self.client = weaviate.Client(
            url=settings.WEAVIATE_URL,
            # For production, pass OpenAI API Key in headers if using text2vec-openai
            additional_headers={
                "X-OpenAI-Api-Key": settings.OPENAI_API_KEY
            }
        )

    def is_ready(self):
        return self.client.is_ready()

vector_db = VectorDBClient()
