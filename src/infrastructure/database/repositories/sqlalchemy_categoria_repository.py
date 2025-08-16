from typing import List, Optional
from sqlalchemy.orm import Session
from src.domain.entities.categoria import Categoria
from src.domain.repositories.categoria_repository import CategoriaRepository
from src.infrastructure.database.models.categoria_model import CategoriaModel

class SQLAlchemyCategoriaRepository(CategoriaRepository):
    """Implementación del repositorio de Categoria usando SQLAlchemy"""
    
    def __init__(self, session: Session):
        self.session = session
    
    def save(self, categoria: Categoria) -> Categoria:
        """Guardar una categoría"""
        categoria_model = CategoriaModel(
            nombre=categoria.nombre,
            created_at=categoria.created_at,
            updated_at=categoria.updated_at
        )
        
        self.session.add(categoria_model)
        self.session.commit()
        self.session.refresh(categoria_model)
        
        return self._to_entity(categoria_model)
    
    def get_by_id(self, categoria_id: int) -> Optional[Categoria]:
        """Obtener una categoría por ID"""
        categoria_model = self.session.query(CategoriaModel).filter(
            CategoriaModel.id == categoria_id
        ).first()
        
        return self._to_entity(categoria_model) if categoria_model else None
    
    def get_all(self) -> List[Categoria]:
        """Obtener todas las categorías"""
        categoria_models = self.session.query(CategoriaModel).all()
        return [self._to_entity(model) for model in categoria_models]
    
    def get_by_nombre(self, nombre: str) -> Optional[Categoria]:
        """Obtener una categoría por nombre"""
        categoria_model = self.session.query(CategoriaModel).filter(
            CategoriaModel.nombre == nombre
        ).first()
        
        return self._to_entity(categoria_model) if categoria_model else None
    
    def update(self, categoria: Categoria) -> Categoria:
        """Actualizar una categoría"""
        categoria_model = self.session.query(CategoriaModel).filter(
            CategoriaModel.id == categoria.id
        ).first()
        
        if not categoria_model:
            raise ValueError("Categoría no encontrada")
        
        categoria_model.nombre = categoria.nombre
        categoria_model.updated_at = categoria.updated_at
        
        self.session.commit()
        self.session.refresh(categoria_model)
        
        return self._to_entity(categoria_model)
    
    def delete(self, categoria_id: int) -> bool:
        """Eliminar una categoría"""
        categoria_model = self.session.query(CategoriaModel).filter(
            CategoriaModel.id == categoria_id
        ).first()
        
        if not categoria_model:
            return False
        
        self.session.delete(categoria_model)
        self.session.commit()
        
        return True
    
    def _to_entity(self, model: CategoriaModel) -> Categoria:
        """Convertir modelo de base de datos a entidad de dominio"""
        return Categoria(
            id=model.id,
            nombre=model.nombre,
            created_at=model.created_at,
            updated_at=model.updated_at
        ) 