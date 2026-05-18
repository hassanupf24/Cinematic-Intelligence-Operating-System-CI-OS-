from src.agents.state import CIOSState
from src.db.chroma_client import chroma_client
from src.db.neo4j_client import neo4j_client
from src.services.llm_client import llm_client

def philosophical_analyst_node(state: CIOSState) -> dict:
    """
    Triggered when CDC <= 0.6 (Healthy Alignment).
    Performs Graph RAG to deconstruct cinema into existential and ethical subtext.
    """
    print("📚 [Philosophical Analyst Agent]: Executing Graph RAG...")
    
    # 1. Semantic Search in ChromaDB (Graph RAG Step 1)
    try:
        collection = chroma_client.get_or_create_collection(name="global_south_theory")
        search_results = collection.query(
            query_texts=["post-colonial alienation and structural dependency"],
            n_results=1
        )
        theory_context = search_results['documents'][0][0] if search_results['documents'] else "No semantic theory found."
    except Exception:
        theory_context = "Offline Fallback: Structural dependency requires absurdist deadlocks to break."

    # 2. Structural Search in Neo4j (Graph RAG Step 2)
    neo4j_query = """
    MATCH (f:Film)-[:EXPLORES]->(p:PhilosophicalFramework)
    RETURN f.title AS title, p.name AS philosophy LIMIT 1
    """
    try:
        neo4j_results = neo4j_client.query(neo4j_query)
        film_context = f"{neo4j_results[0]['title']} explores {neo4j_results[0]['philosophy']}" if neo4j_results else "No structural film found."
    except Exception:
        film_context = "Offline Fallback: The Station (Bab el Hadid) explores Economic Confinement."

    # 3. Offline LLM Synthesis
    prompt = f"""
    You are the CI-OS Philosophical Analyst. The user has a stable CDC score ({state['cdc_score']:.2f}).
    Based on the following retrieved knowledge:
    Theory: {theory_context}
    Film Structure: {film_context}
    
    Write a profound 2-sentence narrative explaining why this film challenges their cognitive state structurally. Do NOT use markdown.
    """
    
    print("   -> Synthesizing narrative via Local LLM...")
    journey_narrative = llm_client.generate(prompt)
    
    # Fallback if LLM is offline
    if "Error:" in journey_narrative:
        journey_narrative = (
            f"📖 NARRATIVE ROUTING (CDC: {state['cdc_score']:.2f}): "
            "User cognitive alignment is stable. Routing cinematic sequence through Global South post-colonial realism "
            "and absurdist deadlocks to expand philosophical awareness."
        )
    
    return {"final_journey": journey_narrative}
