from typing import TypedDict, List, Annotated
import operator

class CIOSState(TypedDict):
    """
    Represents the Global State Machine for the LangGraph Orchestrator.
    """
    user_id: str
    messages: Annotated[List[str], operator.add]
    
    # Aesthetic Feature Vectors
    v_declared: List[float] # What the user claims to like (intellectual/philosophical)
    v_actual: List[float]   # What the user actually watches under stress
    
    # Computed Psycho-metrics
    cdc_score: float
    requires_therapeutic_override: bool
    
    # Output Journey
    final_journey: str
