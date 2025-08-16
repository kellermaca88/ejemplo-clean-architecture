from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.reto import Reto

class RetoRepository(ABC):
    """Repositorio abstracto para la entidad Reto"""
    
    @abstractmethod
    def save(self, reto: Reto) -> Reto:
        """Guardar un reto"""
        pass
    
    @abstractmethod
    def get_by_id(self, reto_id: int) -> Optional[Reto]:
        """Obtener un reto por ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Reto]:
        """Obtener todos los retos"""
        pass
    
    @abstractmethod
    def get_by_categoria(self, categoria_id: int) -> List[Reto]:
        """Obtener retos por categoría"""
        pass
    
    @abstractmethod
    def get_by_dificultad(self, dificultad_id: int) -> List[Reto]:
        """Obtener retos por dificultad"""
        pass
    
    @abstractmethod
    def update(self, reto: Reto) -> Reto:
        """Actualizar un reto"""
        pass
    
    @abstractmethod
    def delete(self, reto_id: int) -> bool:
        """Eliminar un reto"""
        pass 