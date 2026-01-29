import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings"""
    
    # API Keys
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    
    # LLM Configuration
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    LLM_TEMPERATURE: float = float(os.getenv("LLM_TEMPERATURE", "0.1"))
    
    # Generation Limits
    MAX_ROWS_PER_GENERATION: int = int(os.getenv("MAX_ROWS_PER_GENERATION", "10000"))
    DEFAULT_ROWS: int = int(os.getenv("DEFAULT_ROWS", "100"))
    
    # App Settings
    APP_NAME: str = os.getenv("APP_NAME", "Synthetic Data Agent")
    DEBUG_MODE: bool = os.getenv("DEBUG_MODE", "false").lower() == "true"
    
    @classmethod
    def validate(cls) -> bool:
        if not cls.GROQ_API_KEY:
            raise ValueError("❌ Error Crítico: GROQ_API_KEY no encontrada en variables de entorno (.env)")
        return True

settings = Settings()