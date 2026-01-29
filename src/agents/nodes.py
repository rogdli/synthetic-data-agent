from typing import Dict, Any
import pandas as pd
from src.llm.groq_client import GroqClient  
from src.generators.faker_engine import FakerEngine
from src.agents.state import AgentState

try:
    groq_client = GroqClient()
except Exception as e:
    print(f"Warning: No se pudo iniciar Groq: {e}")
    groq_client = None

faker_engine = FakerEngine()

def schema_designer_node(state: AgentState) -> Dict[str, Any]:

    print("🤖 Ejecutando Nodo: Schema Designer")
    
    try:
        if not groq_client:
            raise ValueError("El cliente Groq no está configurado.")

        schema = groq_client.generate_schema(
            user_prompt=state["user_prompt"],
            num_rows=state["num_rows"]
        )
        
        return {
            "schema": schema,
            "status": "schema_generated",
            "messages": [f"Schema generado: {schema.get('table_name', 'dataset')}"]
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Schema generation failed: {str(e)}",
            "messages": [f"Error en Designer: {str(e)}"]
        }

def data_generator_node(state: AgentState) -> Dict[str, Any]:

    print("Ejecutando Nodo: Data Generator")
    
    try:
        schema = state.get("schema")
        if not schema:
            raise ValueError("No se encontró schema en el estado. El nodo anterior falló.")
        
        # Llamamos al motor de datos
        df = faker_engine.generate_data(schema)
        
        return {
            "generated_data": df,
            "status": "data_generated",
            "messages": [f"Datos generados: {len(df)} filas"]
        }
            
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Data generation failed: {str(e)}",
            "messages": [f"Error en Generator: {str(e)}"]
        }

def output_formatter_node(state: AgentState) -> Dict[str, Any]:

    return {
        "status": "completed",
        "messages": ["Flujo finalizado con éxito"]
    }