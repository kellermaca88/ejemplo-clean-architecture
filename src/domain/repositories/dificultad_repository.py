from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.dificultad import Dificultad

class DificultadRepository(ABC):
    """Repositorio abstracto para la entidad Dificultad"""
    
    @abstractmethod
    def save(self, dificultad: Dificultad) -> Dificultad:
        """Guardar una dificultad"""
        pass
    
    @abstractmethod
    def get_by_id(self, dificultad_id: int) -> Optional[Dificultad]:
        """Obtener una dificultad por ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Dificultad]:
        """Obtener todas las dificultades"""
        pass
    
    @abstractmethod
    def get_by_nombre(self, nombre: str) -> Optional[Dificultad]:
        """Obtener una dificultad por nombre"""
        pass
    
    @abstractmethod
    def update(self, dificultad: Dificultad) -> Dificultad:
        """Actualizar una dificultad"""
        pass
    
    @abstractmethod
    def delete(self, dificultad_id: int) -> bool:
        """Eliminar una dificultad"""
        pass 