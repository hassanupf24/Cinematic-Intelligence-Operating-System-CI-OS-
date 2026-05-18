from fastapi import APIRouter
from src.models.schemas import BuildJourneyRequest, BuildJourneyResponse, JourneyStep
from src.agents.orchestrator import cios_app
import uuid

router = APIRouter()

@router.post("/build", response_model=BuildJourneyResponse)
async def build_journey(request: BuildJourneyRequest):
    """
    Enterprise API Endpoint: Generates a Narrative Arc routing path using the Multi-Agent Engine.
    """
    if request.v_actual is None:
        if request.context.detected_stress_index > 0.6:
            v_act = [0.1, 0.15, 0.85, 0.9, 0.05]
        else:
            v_act = [0.85, 0.75, 0.2, 0.1, 0.9]
    else:
        v_act = request.v_actual
        
    state = {
        "user_id": request.user_id,
        "messages": request.messages,
        "v_declared": request.v_declared,
        "v_actual": v_act
    }
    
    result = cios_app.invoke(state)
    
    # Check if the Interview Agent requested a follow-up (Socratic Loop)
    if result.get("final_journey") and result["final_journey"] != "PROCEED" and "ROUTING" not in result["final_journey"]:
        return BuildJourneyResponse(
            journey_id=f"jny_{str(uuid.uuid4())[:8]}",
            strategic_narrative=result["final_journey"],
            routing_path=[]
        )
    
    phase_label = "THESIS_MIRROR" if result.get("requires_therapeutic_override") else "THESIS_CHALLENGE"
    
    response = BuildJourneyResponse(
        journey_id=f"jny_{str(uuid.uuid4())[:8]}",
        strategic_narrative=result["final_journey"],
        routing_path=[
            JourneyStep(
                step=1,
                film_id="cl_film_889",
                title="The Station (باب الحديد)",
                phase=phase_label,
                vector_reasoning=f"Calculated CDC Score: {result.get('cdc_score', 0):.4f}. Routing aligned with current psychological state."
            )
        ]
    )
    
    return response
