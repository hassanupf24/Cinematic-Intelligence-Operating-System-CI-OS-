import sys
import os

# Ensure src can be found if running directly from terminal
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.db.chroma_client import chroma_client
from src.db.neo4j_client import neo4j_client

# 1. Dummy Knowledge Base (Third Cinema & Post-Colonial Theory)
# In a real scenario, we would use LangChain DocumentLoaders to parse PDFs and PDFs of manifestos.
KNOWLEDGE_CHUNKS = [
    {
        "id": "doc_001",
        "text": "Towards a Third Cinema (Solanas & Getino): The camera is a gun that shoots 24 frames per second. Cinema must actively subvert neo-colonial aesthetics and embrace structural dependency themes.",
        "metadata": {"type": "manifesto", "region": "Latin America", "theme": "Dependency Theory"}
    },
    {
        "id": "doc_002",
        "text": "Ousmane Sembène's 'Black Girl' (La Noire de...) captures the absolute alienation of the post-colonial subject trapped within structural European hegemony.",
        "metadata": {"type": "film_analysis", "region": "Africa", "theme": "Alienation"}
    },
    {
        "id": "doc_003",
        "text": "Youssef Chahine's 'The Station' (Bab el Hadid) utilizes claustrophobic spatial framing and hyper-kinetic montage to physically manifest the psychological deadlocks of economic confinement.",
        "metadata": {"type": "film_analysis", "region": "Middle East", "theme": "Economic Confinement"}
    }
]

# 2. Neo4j Cypher Queries for Knowledge Graph Topology
NEO4J_BOOTSTRAP_QUERIES = [
    """
    MERGE (f:Film {id: 'cl_film_889', title: 'The Station (باب الحديد)'})
    MERGE (m:AestheticMovement {name: 'Arab Neo-Realism', region: 'Middle East'})
    MERGE (p:PhilosophicalFramework {name: 'Economic Confinement'})
    MERGE (e:EmotionalState {mood_type: 'Claustrophobia'})
    
    MERGE (f)-[:BELONGS_TO]->(m)
    MERGE (f)-[:EXPLORES]->(p)
    MERGE (f)-[:EVOKES]->(e)
    """,
    """
    MERGE (f:Film {id: 'cl_film_102', title: 'Black Girl (La Noire de...)'})
    MERGE (m:AestheticMovement {name: 'Post-Colonial Realism', region: 'Africa'})
    MERGE (p:PhilosophicalFramework {name: 'Alienation'})
    
    MERGE (f)-[:BELONGS_TO]->(m)
    MERGE (f)-[:EXPLORES]->(p)
    """
]

def ingest_to_chromadb():
    print("📥 Ingesting Texts into ChromaDB (Local Vector Store)...")
    try:
        collection = chroma_client.get_or_create_collection(name="global_south_theory")
        
        docs = [chunk["text"] for chunk in KNOWLEDGE_CHUNKS]
        ids = [chunk["id"] for chunk in KNOWLEDGE_CHUNKS]
        metadatas = [chunk["metadata"] for chunk in KNOWLEDGE_CHUNKS]
        
        # Chroma handles embeddings automatically using sentence-transformers natively offline
        collection.add(
            documents=docs,
            metadatas=metadatas,
            ids=ids
        )
        print(f"✅ Embedded and saved {len(docs)} knowledge chunks to ChromaDB.")
    except Exception as e:
        print(f"⚠️ Warning: ChromaDB could not be reached. Make sure it is running in Docker. Error: {e}")

def ingest_to_neo4j():
    print("🕸️ Ingesting Nodes and Relations into Neo4j (Graph DB)...")
    for query in NEO4J_BOOTSTRAP_QUERIES:
        try:
            neo4j_client.query(query)
            print("   -> Cypher Query Executed successfully.")
        except Exception as e:
            print(f"   ⚠️ Warning: Neo4j could not be reached. Make sure it is running in Docker. Error: {e}")
            break
    print("✅ Knowledge Graph Topologies initialized in Neo4j.")

def run_bootstrap():
    print("🚀 Starting CI-OS Knowledge Bootstrap Pipeline...")
    ingest_to_chromadb()
    ingest_to_neo4j()
    print("🎉 Bootstrap Complete! The Global South Cinema Agent is now armed with Structural Context.")

if __name__ == "__main__":
    run_bootstrap()
