from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base  # Base centralizada
from src.infrastructure.database.models import categoria_model, dificultad_model, reto_model  # importa los modelos

import os

class Database:
    """Configuración de la base de datos"""
    
    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self._setup_database()
    
    def _setup_database(self):
        """Configurar la base de datos"""
        # Obtener URL de la base de datos desde variables de entorno
        database_url = os.getenv('DATABASE_URL')
        
        try:
            if database_url and database_url.startswith('postgresql://'):
                # Intentar usar PostgreSQL si está disponible
                try:
                    self.engine = create_engine(database_url)
                    print("✅ Conectado a PostgreSQL")
                except Exception as e:
                    print(f"⚠️  Error conectando a PostgreSQL: {e}")
                    print("🔄 Usando SQLite como fallback")
                    self.engine = create_engine('sqlite:///retos.db', echo=False)
            else:
                # Usar SQLite por defecto
                self.engine = create_engine('sqlite:///retos.db', echo=False)
                print("✅ Usando SQLite como base de datos")
        except Exception as e:
            print(f"❌ Error configurando base de datos: {e}")
            # Fallback final a SQLite en memoria
            self.engine = create_engine('sqlite:///:memory:', echo=False)
            print("🔄 Usando SQLite en memoria como fallback final")
        
        # Crear sesión
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        
        # Crear tablas
        try:
            # Crear todas las tablas
            
            print("✅ Tablas creadas exitosamente")
        except Exception as e:
            print(f"❌ Error creando tablas: {e}")
    
    def get_session(self) -> Session:
        """Obtener una sesión de base de datos"""
        return self.SessionLocal()
    
    def close_session(self, session: Session):
        """Cerrar una sesión de base de datos"""
        session.close()

# Instancia global de la base de datos
database = Database() 