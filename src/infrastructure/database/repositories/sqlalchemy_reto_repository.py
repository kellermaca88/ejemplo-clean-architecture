from typing import List, Optional
from sqlalchemy.orm import Session
from src.domain.entities.reto import Reto
from src.domain.repositories.reto_repository import RetoRepository
from src.infrastructure.database.models.reto_model import RetoModel

class SQLAlchemyRetoRepository(RetoRepository):
    """Implementación del repositorio de Reto usando SQLAlchemy"""
    
    def __init__(self, session: Session):
        self.session = session
    
    def save(self, reto: Reto) -> Reto:
        """Guardar un reto"""
        reto_model = RetoModel(
            titulo=reto.titulo,
            descripcion=reto.descripcion,
            id_dificultad=reto.id_dificultad,
            id_categoria=reto.id_categoria,
            created_at=reto.created_at,
            updated_at=reto.updated_at
        )
        
        self.session.add(reto_model)
        self.session.commit()
        self.session.refresh(reto_model)
        
        return self._to_entity(reto_model)
    
    def get_by_id(self, reto_id: int) -> Optional[Reto]:
        """Obtener un reto por ID"""
        reto_model = self.session.query(RetoModel).filter(
            RetoModel.id == reto_id
        ).first()
        
        return self._to_entity(reto_model) if reto_model else None
    
    def get_all(self) -> List[Reto]:
        """Obtener todos los retos"""
        reto_models = self.session.query(RetoModel).all()
        return [self._to_entity(model) for model in reto_models]
    
    def get_by_categoria(self, categoria_id: int) -> List[Reto]:
        """Obtener retos por categoría"""
        reto_models = self.session.query(RetoModel).filter(
            RetoModel.id_categoria == categoria_id
        ).all()
        return [self._to_entity(model) for model in reto_models]
    
    def get_by_dificultad(self, dificultad_id: int) -> List[Reto]:
        """Obtener retos por dificultad"""
        reto_models = self.session.query(RetoModel).filter(
            RetoModel.id_dificultad == dificultad_id
        ).all()
        return [self._to_entity(model) for model in reto_models]
    
    def update(self, reto: Reto) -> Reto:
        """Actualizar un reto"""
        reto_model = self.session.query(RetoModel).filter(
            RetoModel.id == reto.id
        ).first()
        
        if not reto_model:
            raise ValueError("Reto no encontrado")
        
        reto_model.titulo = reto.titulo
        reto_model.descripcion = reto.descripcion
        reto_model.id_dificultad = reto.id_dificultad
        reto_model.id_categoria = reto.id_categoria
        reto_model.updated_at = reto.updated_at
        
        self.session.commit()
        self.session.refresh(reto_model)
        
        return self._to_entity(reto_model)
    
    def delete(self, reto_id: int) -> bool:
        """Eliminar un reto"""
        reto_model = self.session.query(RetoModel).filter(
            RetoModel.id == reto_id
        ).first()
        
        if not reto_model:
            return False
        
        self.session.delete(reto_model)
        self.session.commit()
        
        return True
    
    def _to_entity(self, model: RetoModel) -> Reto:
        """Convertir modelo de base de datos a entidad de dominio"""
        return Reto(
            id=model.id,
            titulo=model.titulo,
            descripcion=model.descripcion,
            id_dificultad=model.id_dificultad,
            id_categoria=model.id_categoria,
            created_at=model.created_at,
            updated_at=model.updated_at
        ) 