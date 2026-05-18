from langgraph.graph import StateGraph, END
from src.agents.state import CIOSState
from src.agents.persona_agent import persona_modeling_node
from src.agents.therapeutic_agent import therapeutic_design_node
from src.agents.philosophical_agent import philosophical_analyst_node

def interview_node(state: CIOSState) -> dict:
    """
    Socratic Memory Node: Evaluates if enough contextual depth has been gathered 
    from the user to accurately compute their V_declared and V_actual vectors.
    """
    print("🗣️ [Interview Agent]: Evaluating conversational depth...")
    
    # Check how many messages exist in the state
    user_msg_count = len(state.get("messages", []))
    
    if user_msg_count < 2:
        # Not enough context, ask a Socratic follow-up question
        follow_up = (
            "I hear what you are saying. But let's dig deeper: when the anxiety or frustration peaks, "
            "what kind of imagery or narrative do you instinctively seek out for comfort? "
            "(Provide more context to complete your Psycho-Aesthetic profile)."
        )
        return {"final_journey": follow_up}
    else:
        # Enough context gathered, allow routing to Persona Modeler
        return {"final_journey": "PROCEED"}

def route_from_interview(state: CIOSState) -> str:
    """
    If the interview agent requires more context, it returns a follow-up question and we halt.
    Otherwise, we proceed to compute the CDC score.
    """
    if state.get("final_journey") != "PROCEED":
        return "end"
    return "persona_modeler"

def route_based_on_cdc(state: CIOSState) -> str:
    """
    Conditional routing logic based on the calculated CDC score.
    """
    if state.get("requires_therapeutic_override"):
        return "therapeutic_designer"
    return "philosophical_analyst"

def build_cios_orchestrator():
    """
    Constructs the State-Graph Multi-Agent Architecture for CI-OS with Socratic Memory.
    """
    workflow = StateGraph(CIOSState)

    # Add Nodes
    workflow.add_node("interview_agent", interview_node)
    workflow.add_node("persona_modeler", persona_modeling_node)
    workflow.add_node("therapeutic_designer", therapeutic_design_node)
    workflow.add_node("philosophical_analyst", philosophical_analyst_node)

    # Entry Point
    workflow.set_entry_point("interview_agent")

    # Routing from Interview Agent
    workflow.add_conditional_edges(
        "interview_agent",
        route_from_interview,
        {
            "end": END,
            "persona_modeler": "persona_modeler"
        }
    )

    # Routing from Persona Modeler
    workflow.add_conditional_edges(
        "persona_modeler",
        route_based_on_cdc,
        {
            "therapeutic_designer": "therapeutic_designer",
            "philosophical_analyst": "philosophical_analyst"
        }
    )

    workflow.add_edge("therapeutic_designer", END)
    workflow.add_edge("philosophical_analyst", END)

    # For LangGraph < 0.1, we don't pass a checkpointer here directly, 
    # the state is managed externally via the FastAPI session or DB.
    app = workflow.compile()
    return app

# Expose the compiled app
cios_app = build_cios_orchestrator()
