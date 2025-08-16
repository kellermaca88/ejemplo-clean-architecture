from typing import List, Optional
from src.domain.entities.dificultad import Dificultad
from src.domain.repositories.dificultad_repository import DificultadRepository

class CreateDificultadUseCase:
    """Caso de uso para crear una dificultad"""
    
    def __init__(self, dificultad_repository: DificultadRepository):
        self.dificultad_repository = dificultad_repository
    
    def execute(self, nombre: str) -> Dificultad:
        """Ejecutar el caso de uso"""
        # Validar entrada
        if not nombre or not nombre.strip():
            raise ValueError("El nombre de la dificultad es requerido")
        
        nombre = nombre.strip()
        
        # Verificar si ya existe una dificultad con ese nombre
        existing_dificultad = self.dificultad_repository.get_by_nombre(nombre)
        if existing_dificultad:
            raise ValueError("Ya existe una dificultad con ese nombre")
        
        # Crear la entidad
        dificultad = Dificultad(id=None, nombre=nombre)
        
        # Guardar en el repositorio
        return self.dificultad_repository.save(dificultad)

class GetDificultadUseCase:
    """Caso de uso para obtener una dificultad por ID"""
    
    def __init__(self, dificultad_repository: DificultadRepository):
        self.dificultad_repository = dificultad_repository
    
    def execute(self, dificultad_id: int) -> Optional[Dificultad]:
        """Ejecutar el caso de uso"""
        return self.dificultad_repository.get_by_id(dificultad_id)

class GetAllDificultadesUseCase:
    """Caso de uso para obtener todas las dificultades"""
    
    def __init__(self, dificultad_repository: DificultadRepository):
        self.dificultad_repository = dificultad_repository
    
    def execute(self) -> List[Dificultad]:
        """Ejecutar el caso de uso"""
        return self.dificultad_repository.get_all()

class UpdateDificultadUseCase:
    """Caso de uso para actualizar una dificultad"""
    
    def __init__(self, dificultad_repository: DificultadRepository):
        self.dificultad_repository = dificultad_repository
    
    def execute(self, dificultad_id: int, nombre: str) -> Dificultad:
        """Ejecutar el caso de uso"""
        # Validar entrada
        if not nombre or not nombre.strip():
            raise ValueError("El nombre de la dificultad es requerido")
        
        nombre = nombre.strip()
        
        # Obtener la dificultad existente
        dificultad = self.dificultad_repository.get_by_id(dificultad_id)
        if not dificultad:
            raise ValueError("Dificultad no encontrada")
        
        # Verificar si ya existe otra dificultad con ese nombre
        existing_dificultad = self.dificultad_repository.get_by_nombre(nombre)
        if existing_dificultad and existing_dificultad.id != dificultad_id:
            raise ValueError("Ya existe una dificultad con ese nombre")
        
        # Actualizar la entidad
        dificultad.update_nombre(nombre)
        
        # Guardar en el repositorio
        return self.dificultad_repository.update(dificultad)

class DeleteDificultadUseCase:
    """Caso de uso para eliminar una dificultad"""
    
    def __init__(self, dificultad_repository: DificultadRepository):
        self.dificultad_repository = dificultad_repository
    
    def execute(self, dificultad_id: int) -> bool:
        """Ejecutar el caso de uso"""
        # Verificar que la dificultad existe
        dificultad = self.dificultad_repository.get_by_id(dificultad_id)
        if not dificultad:
            raise ValueError("Dificultad no encontrada")
        
        # Eliminar del repositorio
        return self.dificultad_repository.delete(dificultad_id) 