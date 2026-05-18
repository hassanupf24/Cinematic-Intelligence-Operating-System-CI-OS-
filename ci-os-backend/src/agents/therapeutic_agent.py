from src.agents.state import CIOSState
from src.services.llm_client import llm_client

def therapeutic_design_node(state: CIOSState) -> dict:
    """
    Triggered when CDC > 0.6. 
    Crafts structured emotional stabilization via Local LLM.
    """
    print("🏥 [Therapeutic Design Agent]: Bypassing intellectualization...")
    
    prompt = f"""
    You are the CI-OS Therapeutic Experience Designer. The user has a dangerous Cognitive Dissonance Coefficient (CDC) of {state['cdc_score']:.2f}, indicating acute stress.
    
    Write a comforting, highly restorative 2-sentence narrative explaining that we are bypassing philosophical challenges to provide a purely cathartic cinematic exit route. Do NOT use markdown.
    """
    
    print("   -> Synthesizing cathartic narrative via Local LLM...")
    journey_narrative = llm_client.generate(prompt)
    
    if "Error:" in journey_narrative:
        journey_narrative = (
            f"🚨 NARRATIVE ROUTING (CDC: {state['cdc_score']:.2f}): "
            "System has detected acute structural exhaustion. "
            "Generating a comforting, highly restorative cinematic catharsis sequence."
        )
    
    return {"final_journey": journey_narrative}
