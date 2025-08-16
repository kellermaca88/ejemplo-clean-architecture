import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    
    # Configuración de base de datos
    DATABASE_URL = os.environ.get('DATABASE_URL', None)
    
    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL
    else:
        # Fallback a SQLite si no hay variables de entorno
        SQLALCHEMY_DATABASE_URI = 'sqlite:///retos.db'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False 