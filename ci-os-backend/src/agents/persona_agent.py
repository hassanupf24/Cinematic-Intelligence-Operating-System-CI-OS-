from src.agents.state import CIOSState
from src.utils.cdc_calculator import calculate_cdc

def persona_modeling_node(state: CIOSState) -> dict:
    """
    Monitors identity evolution and tracks alignment anomalies via the 
    Cognitive Dissonance Coefficient (CDC).
    """
    print("🧠 [Persona Modeling Agent]: Analyzing user vectors...")
    
    cdc_score = calculate_cdc(state["v_declared"], state["v_actual"])
    
    # If CDC > 0.6, the system detects severe cognitive dissonance (acute stress).
    override = cdc_score > 0.6
    
    print(f"   => Calculated CDC Score: {cdc_score:.4f}")
    if override:
        print("   🚨 TRIGGER: Cognitive Dissonance Threshold Exceeded!")
    
    return {
        "cdc_score": cdc_score,
        "requires_therapeutic_override": override
    }
