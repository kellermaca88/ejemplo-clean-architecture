from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Dificultad:
    """Entidad de dominio Dificultad"""
    id: Optional[int]
    nombre: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        if self.id is None:
            self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def is_valid(self) -> bool:
        """Validar que la dificultad sea válida"""
        return bool(self.nombre and self.nombre.strip())
    
    def update_nombre(self, nuevo_nombre: str) -> None:
        """Actualizar el nombre de la dificultad"""
        if not nuevo_nombre or not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.nombre = nuevo_nombre.strip()
        self.updated_at = datetime.utcnow() 