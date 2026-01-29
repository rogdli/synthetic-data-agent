from langgraph.graph import StateGraph, END
from src.agents.state import AgentState
from src.agents.nodes import schema_designer_node, data_generator_node, output_formatter_node
from typing import Literal

def route_schema_check(state: AgentState) -> Literal["data_generator", "end_error"]:

    schema = state.get("schema")
    if schema and "columns" in schema and len(schema["columns"]) > 0:
        return "data_generator"
    else:
        return "end_error"
    
def create_graph():

    workflow = StateGraph(AgentState)
    
    workflow.add_node("schema_designer", schema_designer_node)
    workflow.add_node("data_generator", data_generator_node)
    workflow.add_node("output_formatter", output_formatter_node)
    
    # Empezamos en el diseñador
    workflow.set_entry_point("schema_designer")
    
    # ..del diseñador pasamos al generador
    workflow.add_conditional_edges(
        "schema_designer",         
        route_schema_check,         
        {                           
            "data_generator": "data_generator",
            "end_error": END
        }
    )    
    # del generador pasamos al formateador
    workflow.add_edge("data_generator", "output_formatter")
    
    # dle formateador terminamos
    workflow.add_edge("output_formatter", END)
    
    app = workflow.compile()
    
    return app