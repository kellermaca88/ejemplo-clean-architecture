from typing import List, Optional
from sqlalchemy.orm import Session
from src.domain.entities.dificultad import Dificultad
from src.domain.repositories.dificultad_repository import DificultadRepository
from src.infrastructure.database.models.dificultad_model import DificultadModel

class SQLAlchemyDificultadRepository(DificultadRepository):
    """Implementación del repositorio de Dificultad usando SQLAlchemy"""
    
    def __init__(self, session: Session):
        self.session = session
    
    def save(self, dificultad: Dificultad) -> Dificultad:
        """Guardar una dificultad"""
        dificultad_model = DificultadModel(
            nombre=dificultad.nombre,
            created_at=dificultad.created_at,
            updated_at=dificultad.updated_at
        )
        
        self.session.add(dificultad_model)
        self.session.commit()
        self.session.refresh(dificultad_model)
        
        return self._to_entity(dificultad_model)
    
    def get_by_id(self, dificultad_id: int) -> Optional[Dificultad]:
        """Obtener una dificultad por ID"""
        dificultad_model = self.session.query(DificultadModel).filter(
            DificultadModel.id == dificultad_id
        ).first()
        
        return self._to_entity(dificultad_model) if dificultad_model else None
    
    def get_all(self) -> List[Dificultad]:
        """Obtener todas las dificultades"""
        dificultad_models = self.session.query(DificultadModel).all()
        return [self._to_entity(model) for model in dificultad_models]
    
    def get_by_nombre(self, nombre: str) -> Optional[Dificultad]:
        """Obtener una dificultad por nombre"""
        dificultad_model = self.session.query(DificultadModel).filter(
            DificultadModel.nombre == nombre
        ).first()
        
        return self._to_entity(dificultad_model) if dificultad_model else None
    
    def update(self, dificultad: Dificultad) -> Dificultad:
        """Actualizar una dificultad"""
        dificultad_model = self.session.query(DificultadModel).filter(
            DificultadModel.id == dificultad.id
        ).first()
        
        if not dificultad_model:
            raise ValueError("Dificultad no encontrada")
        
        dificultad_model.nombre = dificultad.nombre
        dificultad_model.updated_at = dificultad.updated_at
        
        self.session.commit()
        self.session.refresh(dificultad_model)
        
        return self._to_entity(dificultad_model)
    
    def delete(self, dificultad_id: int) -> bool:
        """Eliminar una dificultad"""
        dificultad_model = self.session.query(DificultadModel).filter(
            DificultadModel.id == dificultad_id
        ).first()
        
        if not dificultad_model:
            return False
        
        self.session.delete(dificultad_model)
        self.session.commit()
        
        return True
    
    def _to_entity(self, model: DificultadModel) -> Dificultad:
        """Convertir modelo de base de datos a entidad de dominio"""
        return Dificultad(
            id=model.id,
            nombre=model.nombre,
            created_at=model.created_at,
            updated_at=model.updated_at
        ) 