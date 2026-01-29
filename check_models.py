import google.generativeai as genai
import os
from dotenv import load_dotenv

# Cargar la key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: No se encontró la GEMINI_API_KEY en el archivo .env")
else:
    print(f"✅ Key encontrada: {api_key[:5]}...")
    
    try:
        genai.configure(api_key=api_key)
        
        print("\n🔍 Buscando modelos disponibles para 'generateContent'...")
        available_models = []
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f" - {m.name}")
                available_models.append(m.name)
        
        if not available_models:
            print("\n❌ No se encontraron modelos. Revisa tu API Key o permisos.")
        else:
            print("\n✅ Copia uno de los nombres de arriba (sin 'models/') en tu archivo .env")

    except Exception as e:
        print(f"\n❌ Error de conexión: {e}")