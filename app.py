"""
Synthetic Data Agent - Entry Point (LangGraph Version)
"""
import streamlit as st
from dotenv import load_dotenv
import pandas as pd
from src.config.settings import settings
from src.agents.graph import create_graph

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(page_title="Synthetic Data Agent", page_icon="🤖", layout="wide")

def main():
    st.title("🤖 Synthetic Data Agent")
    st.markdown("Generación de datasets sintéticos orquestada por **LangGraph**.")
    st.markdown("Hecho por Rodrigo Villegas (GitHub: @rogdli)")

    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuración")
        num_rows = st.number_input(
            "Filas a generar",
            min_value=10, max_value=settings.MAX_ROWS_PER_GENERATION,
            value=settings.DEFAULT_ROWS, step=100
        )
    
    # Input Principal
    user_prompt = st.text_area(
        "Describe tu dataset:",
        placeholder="Ej: Genera 100 clientes con nombre, email, edad y ciudad.",
        height=100
    )
    
    if st.button("🚀 Ejecutar Agente", type="primary"):
        if not user_prompt:
            st.error("Por favor describe los datos.")
            return

        # --- AQUÍ ESTÁ LA MAGIA DE LANGGRAPH ---
        agent_app = create_graph()
        
        # Estado inicial
        initial_state = {
            "user_prompt": user_prompt,
            "num_rows": num_rows,
            "messages": [],
            "status": "init"
        }
        
        status_container = st.container()
        
        with st.spinner("🤖 Los agentes están trabajando..."):
            try:
                # Ejecutamos el grafo completo
                final_state = agent_app.invoke(initial_state)
                
                # Mostrar traza de ejecución (Logs de los agentes)
                with status_container:
                    with st.expander("🕵️ Ver traza de ejecución (LangGraph)", expanded=False):
                        for msg in final_state.get("messages", []):
                            st.write(msg)

                # Mostrar Resultados
                if final_state.get("status") == "completed":
                    st.success("✅ ¡Proceso completado!")
                    
                    # 1. Mostrar Schema
                    if final_state.get("schema"):
                        with st.expander("Ver Schema JSON generado", expanded=False):
                            st.json(final_state["schema"])
                    
                    # 2. Mostrar Datos
                    df = final_state.get("generated_data")
                    if df is not None and not df.empty:
                        st.subheader("📊 Datos Generados")
                        st.dataframe(df.head(50), use_container_width=True)
                        
                        # Botón Descarga
                        csv = df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            label="💾 Descargar CSV",
                            data=csv,
                            file_name=f"{final_state['schema'].get('table_name', 'data')}.csv",
                            mime="text/csv",
                            type="primary"
                        )
                else:
                    st.error(f"Error en el flujo: {final_state.get('error_message')}")

            except Exception as e:
                st.error(f"Error crítico en el grafo: {e}")

if __name__ == "__main__":
    main()