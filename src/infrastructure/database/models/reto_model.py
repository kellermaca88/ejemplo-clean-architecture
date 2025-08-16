from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime
from src.infrastructure.database.base import Base


class RetoModel(Base):
    """Modelo de base de datos para Reto"""
    __tablename__ = 'retos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(200), nullable=False)
    descripcion = Column(Text, nullable=False)
    id_dificultad = Column(Integer, ForeignKey('dificultades.id'), nullable=False)
    id_categoria = Column(Integer, ForeignKey('categorias.id'), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<RetoModel(id={self.id}, titulo="{self.titulo}")>' 