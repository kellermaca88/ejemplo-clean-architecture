from sqlalchemy import Column, Integer, String, DateTime

from datetime import datetime

from src.infrastructure.database.base import Base

class CategoriaModel(Base):
    """Modelo de base de datos para Categoria"""
    __tablename__ = 'categorias'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<CategoriaModel(id={self.id}, nombre="{self.nombre}")>' 