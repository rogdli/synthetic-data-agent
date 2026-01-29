"""
State definition for LangGraph
"""
from typing import TypedDict, Optional, List, Dict, Any
from typing_extensions import Annotated
import operator

class AgentState(TypedDict):
    """
    State shared across all agent nodes
    """
    # User inputs
    user_prompt: str
    num_rows: int
    
    # Generated schema
    schema: Optional[Dict[str, Any]]
    
    # Generated data
    generated_data: Optional[Any]  # Will be pandas DataFrame
    
    # Status and errors
    status: str  # "init", "schema_generated", "data_generated", "error"
    error_message: Optional[str]
    
    # Iteration tracking
    messages: Annotated[List[str], operator.add]