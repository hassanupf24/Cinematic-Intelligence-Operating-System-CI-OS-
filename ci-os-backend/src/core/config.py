from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Cinematic Intelligence Operating System (CI-OS) V2"
    API_V1_STR: str = "/api/v1"
    
    # SQLite
    DATABASE_URL: str
    
    # Neo4j
    NEO4J_URI: str
    NEO4J_USER: str
    NEO4J_PASSWORD: str
    
    # ChromaDB
    CHROMA_HOST: str
    CHROMA_PORT: int
    
    # APIs
    OPENAI_API_KEY: str
    TMDB_API_KEY: str

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
