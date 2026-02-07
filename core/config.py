import os
from dotenv import load_dotenv  
from pathlib import Path

envPath = Path(".")/".env"
load_dotenv(dotenv_path=envPath)

class Settings:
    PROJECT_TITLE:str = "Test LLM"
    PROJECT_VERSION:str = "0.1.0"
    
    POSTGRES_USER:str=os.getenv("POSTGRES_USER")
    POSTGRES_PASSWORD:str=os.getenv("POSTGRES_PASSWORD")
    POSTGRES_SERVER:str=os.getenv("POSTGRES_SERVER","localhost")
    POSTGRES_PORT:str=os.getenv("POSTGRES_PORT",5432)
    POSTGRES_DB:str=os.getenv("POSTGRES_DB")
    DATABASE_URL: str = (
        f"postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_SERVER}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )
    
settings = Settings