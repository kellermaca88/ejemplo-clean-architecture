from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Reto:
    """Entidad de dominio Reto"""
    id: Optional[int]
    titulo: str
    descripcion: str
    id_dificultad: int
    id_categoria: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        if self.id is None:
            self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def is_valid(self) -> bool:
        """Validar que el reto sea válido"""
        return bool(
            self.titulo and self.titulo.strip() and
            self.descripcion and self.descripcion.strip() and
            self.id_dificultad and self.id_categoria
        )
    
    def update_titulo(self, nuevo_titulo: str) -> None:
        """Actualizar el título del reto"""
        if not nuevo_titulo or not nuevo_titulo.strip():
            raise ValueError("El título no puede estar vacío")
        self.titulo = nuevo_titulo.strip()
        self.updated_at = datetime.utcnow()
    
    def update_descripcion(self, nueva_descripcion: str) -> None:
        """Actualizar la descripción del reto"""
        if not nueva_descripcion or not nueva_descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self.descripcion = nueva_descripcion.strip()
        self.updated_at = datetime.utcnow()
    
    def update_dificultad(self, nueva_dificultad_id: int) -> None:
        """Actualizar la dificultad del reto"""
        if not nueva_dificultad_id:
            raise ValueError("La dificultad es requerida")
        self.id_dificultad = nueva_dificultad_id
        self.updated_at = datetime.utcnow()
    
    def update_categoria(self, nueva_categoria_id: int) -> None:
        """Actualizar la categoría del reto"""
        if not nueva_categoria_id:
            raise ValueError("La categoría es requerida")
        self.id_categoria = nueva_categoria_id
        self.updated_at = datetime.utcnow() 