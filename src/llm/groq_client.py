import os
from groq import Groq
import json

class GroqClient:
    def __init__(self):
        # Asegúrate de tener GROQ_API_KEY en tu .env
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        # Usamos Llama3-70b que es excelente para JSON
        self.model = "llama-3.3-70b-versatile"

    def generate_schema(self, user_prompt: str, num_rows: int) -> dict:
        print(f"⚡ Consultando a Groq (Llama3)...")
        
        system_prompt = f"""
        Actúa como un Senior Data Engineer. Genera un esquema JSON para un dataset sintético.
        
        INPUT DEL USUARIO: "{user_prompt}"
        CANTIDAD DE FILAS: {num_rows}
        
        REGLAS DE INTERPRETACIÓN INTELIGENTE:
        1. LISTAS/CATEGORÍAS: Si el usuario da opciones (ej: "Platino o Gold", "A, B o C"), DEBES usar:
           "constraints": {{ "elements": ["Platino", "Gold"] }}
        
        2. FECHAS:
           - Si es "Nacimiento/Cumpleaños": usa faker_method: "date_of_birth".
           - Si es "Alta/Registro/Transacción": usa faker_method: "date_this_decade".
        
        3. RANGOS NUMÉRICOS:
           Interpreta el contexto (ej: "Salario alto" -> min: 50000).

        4. GÉNERO:
           - "Mujeres" -> faker_method: "name_female"
           - "Hombres" -> faker_method: "name_male"
           - "Mixto/General" -> faker_method: "name"

        ESTRUCTURA JSON:
        {{
            "table_name": "snake_case",
            "description": "...",
            "num_rows": {num_rows},
            "columns": [
                {{
                    "name": "col_name",
                    "type": "string|integer|float|boolean|date",
                    "faker_method": "metodo_faker",
                    "constraints": {{ 
                        "min": 0, "max": 100, 
                        "elements": ["OpcionA", "OpcionB"] 
                    }}
                }}
            ],
            "special_rules": []
        }}
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Schema para: {user_prompt}"}
                ],
                model=self.model,
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            
            return json.loads(chat_completion.choices[0].message.content)
            
        except Exception as e:
            print(f"❌ Error Groq: {e}")
            raise e