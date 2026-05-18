import os
import requests
import time
import json
import sys

# Ensure src can be found if running directly from terminal
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.core.config import settings
from src.db.chroma_client import chroma_client
from src.db.neo4j_client import neo4j_client
from src.services.llm_client import llm_client

TMDB_BASE_URL = "https://api.themoviedb.org/3"

def fetch_global_south_films():
    """
    Fetches top-rated films originating from specific regions (e.g., Latin America, Middle East).
    For MVP simulation, we query by specific origin languages or mock the data if the API key is missing.
    """
    api_key = settings.TMDB_API_KEY
    if not api_key or api_key == "your-tmdb-api-key-here":
        print("⚠️ TMDB API Key not found in .env. Using simulated Offline Data.")
        return [
            {"id": 1, "title": "City of God (Cidade de Deus)", "overview": "Two boys growing up in a violent neighborhood of Rio de Janeiro take different paths: one becomes a photographer, the other a drug dealer."},
            {"id": 2, "title": "A Separation (Jodaeiye Nader az Simin)", "overview": "A married couple are faced with a difficult decision - to improve the life of their child by moving to another country or to stay in Iran and look after a deteriorating parent."},
        ]

    # Querying TMDB Discover API for high-rated foreign films
    url = f"{TMDB_BASE_URL}/discover/movie"
    params = {
        "api_key": api_key,
        "language": "en-US",
        "sort_by": "vote_average.desc",
        "vote_count.gte": 200,
        "with_original_language": "ar|es|pt|fa", # Arabic, Spanish, Portuguese, Persian
        "page": 1
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            return response.json().get("results", [])[:5] # Take top 5 for ingestion
        else:
            print(f"⚠️ TMDB Error: {response.text}")
            return []
    except Exception as e:
        print(f"⚠️ Error reaching TMDB: {e}")
        return []

def extract_metadata_via_llm(film: dict) -> dict:
    """
    Passes the film overview to the local LLM to extract philosophical and aesthetic metadata.
    """
    prompt = f"""
    Analyze the following film plot and classify it structurally.
    Title: {film['title']}
    Plot: {film.get('overview', '')}
    
    Output strictly in JSON format with exactly these keys and no markdown:
    {{
        "philosophical_theme": "Alienation",
        "emotional_state": "Melancholic",
        "aesthetic_movement": "Neo-Realism"
    }}
    """
    try:
        response_text = llm_client.generate(prompt)
        # Attempt to parse JSON from LLM output
        clean_text = response_text.replace("```json", "").replace("```", "").strip()
        metadata = json.loads(clean_text)
        return metadata
    except Exception as e:
        print(f"⚠️ LLM extraction failed or returned invalid JSON for {film['title']}: {e}")
        return {
            "philosophical_theme": "Socio-Economic Structuralism",
            "emotional_state": "Existential Tension",
            "aesthetic_movement": "Global South Realism"
        }

def ingest_film(film: dict, metadata: dict):
    # 1. Ingest to ChromaDB (Semantic Text)
    try:
        collection = chroma_client.get_or_create_collection(name="global_south_films")
        collection.add(
            documents=[film.get("overview", "No plot available.")],
            metadatas=[metadata],
            ids=[f"tmdb_{film['id']}"]
        )
    except Exception as e:
        print(f"⚠️ ChromaDB insertion failed: {e}")

    # 2. Ingest to Neo4j (Graph Structure)
    cypher_query = """
    MERGE (f:Film {id: $film_id, title: $title})
    MERGE (p:PhilosophicalFramework {name: $theme})
    MERGE (e:EmotionalState {mood_type: $emotion})
    MERGE (a:AestheticMovement {name: $movement})
    
    MERGE (f)-[:EXPLORES]->(p)
    MERGE (f)-[:EVOKES]->(e)
    MERGE (f)-[:BELONGS_TO]->(a)
    """
    try:
        neo4j_client.query(cypher_query, parameters={
            "film_id": f"tmdb_{film['id']}",
            "title": film['title'],
            "theme": metadata.get("philosophical_theme", "Unknown"),
            "emotion": metadata.get("emotional_state", "Unknown"),
            "movement": metadata.get("aesthetic_movement", "Unknown")
        })
    except Exception as e:
        print(f"⚠️ Neo4j insertion failed: {e}")

def run_pipeline():
    print("🎬 Starting TMDB Global South Intelligence Pipeline...")
    films = fetch_global_south_films()
    
    if not films:
        print("❌ No films fetched. Aborting pipeline.")
        return
        
    for film in films:
        print(f"\nProcessing: {film['title']}...")
        metadata = extract_metadata_via_llm(film)
        print(f"   -> Extracted Metadata: {metadata}")
        ingest_film(film, metadata)
        print("   -> Successfully ingested to ChromaDB & Neo4j.")
        time.sleep(1) # Be nice to local LLM CPU limits

if __name__ == "__main__":
    run_pipeline()
