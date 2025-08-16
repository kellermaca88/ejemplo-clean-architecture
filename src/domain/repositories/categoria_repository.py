from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.categoria import Categoria

class CategoriaRepository(ABC):
    """Repositorio abstracto para la entidad Categoria"""
    
    @abstractmethod
    def save(self, categoria: Categoria) -> Categoria:
        """Guardar una categoría"""
        pass
    
    @abstractmethod
    def get_by_id(self, categoria_id: int) -> Optional[Categoria]:
        """Obtener una categoría por ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Categoria]:
        """Obtener todas las categorías"""
        pass
    
    @abstractmethod
    def get_by_nombre(self, nombre: str) -> Optional[Categoria]:
        """Obtener una categoría por nombre"""
        pass
    
    @abstractmethod
    def update(self, categoria: Categoria) -> Categoria:
        """Actualizar una categoría"""
        pass
    
    @abstractmethod
    def delete(self, categoria_id: int) -> bool:
        """Eliminar una categoría"""
        pass 