from pydantic import BaseModel
from typing import Optional, List

class JourneyContext(BaseModel):
    detected_stress_index: float
    trigger: str
    edge_mode_active: bool

class JourneyParameters(BaseModel):
    total_steps: int
    prioritize_global_south: bool

class BuildJourneyRequest(BaseModel):
    user_id: str
    messages: Optional[List[str]] = []
    context: JourneyContext
    philosophical_lens: str
    journey_parameters: JourneyParameters
    
    # Vectors to test the CDC logic directly through the API
    v_declared: Optional[List[float]] = [0.9, 0.8, 0.1, 0.2, 0.95]
    v_actual: Optional[List[float]] = None

class JourneyStep(BaseModel):
    step: int
    film_id: str
    title: str
    phase: str
    vector_reasoning: str

class BuildJourneyResponse(BaseModel):
    journey_id: str
    strategic_narrative: str
    routing_path: List[JourneyStep]
