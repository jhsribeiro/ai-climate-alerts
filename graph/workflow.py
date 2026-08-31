from langgraph.graph import StateGraph, END
from graph.state import AppState
from graph.nodes import (
    load_policyholders,
    collect_weather,
    decision_engine,
    generate_messages,
    simulate_notifications
)

def create_workflow() -> StateGraph:
    workflow = StateGraph(AppState)
    
    workflow.add_node("load_policyholders", load_policyholders)
    workflow.add_node("collect_weather", collect_weather)
    workflow.add_node("decision_engine", decision_engine)
    workflow.add_node("generate_messages", generate_messages)
    workflow.add_node("simulate_notifications", simulate_notifications)
    
    workflow.set_entry_point("load_policyholders")
    
    workflow.add_edge("load_policyholders", "collect_weather")
    workflow.add_edge("collect_weather", "decision_engine")
    workflow.add_edge("decision_engine", "generate_messages")
    workflow.add_edge("generate_messages", "simulate_notifications")
    workflow.add_edge("simulate_notifications", END)
    
    return workflow.compile()
