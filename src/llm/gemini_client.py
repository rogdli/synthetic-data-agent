"""Gemini API client wrapper"""
import google.generativeai as genai
from typing import Optional
import json
import re
import time
from src.config.settings import settings

class GeminiClient:
    def __init__(self):
        try:
            genai.configure(api_key=settings.GEMINI_API_KEY)
            
            # Configuración de Seguridad: TODO PERMITIDO
            safety_settings = [
                {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
            ]

            self.model = genai.GenerativeModel(
                model_name=settings.GEMINI_MODEL,
                safety_settings=safety_settings,
                generation_config={
                    "temperature": settings.GEMINI_TEMPERATURE,
                    "max_output_tokens": settings.GEMINI_MAX_OUTPUT_TOKENS,
                    "response_mime_type": "application/json"
                }
            )
        except Exception as e:
            print(f"Error init Gemini: {e}")
            raise

    def generate_schema(self, user_prompt: str, num_rows: int) -> dict:
        """
        Intenta generar con Gemini. Si falla por CUOTA o ERROR, devuelve un MOCK (Simulación)
        para permitir que el desarrollo continúe sin bloqueos.
        """
        
        # --- PLAN B: DATOS DE RESPALDO (MOCK) ---
        MOCK_SCHEMA = {
            "table_name": "mock_backup_data",
            "description": "⚠️ DATA GENERADA EN MODO RESPALDO (API FALLÓ) ⚠️",
            "num_rows": num_rows,
            "columns": [
                {"name": "id_usuario", "type": "integer", "faker_method": "random_int(min=1, max=9999)", "constraints": {"unique": True}},
                {"name": "nombre_completo", "type": "string", "faker_method": "name", "constraints": {"nullable": False}},
                {"name": "email_contacto", "type": "string", "faker_method": "email", "constraints": {"unique": True}},
                {"name": "pais_origen", "type": "string", "faker_method": "country", "constraints": {}},
                {"name": "es_vip", "type": "boolean", "faker_method": "boolean", "constraints": {}},
                {"name": "total_gastado", "type": "float", "faker_method": "pyfloat(min_value=100, max_value=50000)", "constraints": {}}
            ],
            "special_rules": ["Mode Mock Active due to API Error"]
        }

        print(f"🔄 Intentando conectar con Gemini...")

        try:
            # 1. INTENTO REAL (PLAN A)
            system_prompt = f"""
            Actúa como Data Engineer. Genera JSON para: "{user_prompt}". Filas: {num_rows}.
            Formato OBLIGATORIO: {{"table_name": "str", "columns": [...]}}
            """
            response = self.model.generate_content(system_prompt)
            
            # Limpieza de respuesta
            text = response.text.strip()
            if text.startswith("```"):
                text = re.sub(r"^```(?:json)?\s*", "", text)
                text = re.sub(r"\s*```$", "", text)
            
            print("✅ ¡Éxito! Gemini generó el schema real.")
            return json.loads(text)

        except Exception as e:
            # 2. CAPTURA DEL ERROR Y ACTIVACIÓN DEL PLAN B
            print(f"⚠️ FALLÓ GEMINI: {str(e)}")
            print("🛡️ ACTIVANDO MODO MOCK (Respuesto) para continuar...")
            return MOCK_SCHEMA

    def refine_schema(self, schema: dict, feedback: str) -> dict:
        # (Dejar igual o implementar similar si se usa)
        pass