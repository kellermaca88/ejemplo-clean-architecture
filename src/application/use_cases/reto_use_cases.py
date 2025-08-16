from typing import List, Optional
from src.domain.entities.reto import Reto
from src.domain.repositories.reto_repository import RetoRepository
from src.domain.repositories.categoria_repository import CategoriaRepository
from src.domain.repositories.dificultad_repository import DificultadRepository

class CreateRetoUseCase:
    """Caso de uso para crear un reto"""
    
    def __init__(self, reto_repository: RetoRepository, 
                 categoria_repository: CategoriaRepository,
                 dificultad_repository: DificultadRepository):
        self.reto_repository = reto_repository
        self.categoria_repository = categoria_repository
        self.dificultad_repository = dificultad_repository
    
    def execute(self, titulo: str, descripcion: str, id_dificultad: int, id_categoria: int) -> Reto:
        """Ejecutar el caso de uso"""
        # Validar entrada
        if not titulo or not titulo.strip():
            raise ValueError("El título del reto es requerido")
        
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción del reto es requerida")
        
        if not id_dificultad:
            raise ValueError("La dificultad es requerida")
        
        if not id_categoria:
            raise ValueError("La categoría es requerida")
        
        # Verificar que la categoría existe
        categoria = self.categoria_repository.get_by_id(id_categoria)
        if not categoria:
            raise ValueError("Categoría no encontrada")
        
        # Verificar que la dificultad existe
        dificultad = self.dificultad_repository.get_by_id(id_dificultad)
        if not dificultad:
            raise ValueError("Dificultad no encontrada")
        
        # Crear la entidad
        reto = Reto(
            id=None,
            titulo=titulo.strip(),
            descripcion=descripcion.strip(),
            id_dificultad=id_dificultad,
            id_categoria=id_categoria
        )
        
        # Guardar en el repositorio
        return self.reto_repository.save(reto)

class GetRetoUseCase:
    """Caso de uso para obtener un reto por ID"""
    
    def __init__(self, reto_repository: RetoRepository):
        self.reto_repository = reto_repository
    
    def execute(self, reto_id: int) -> Optional[Reto]:
        """Ejecutar el caso de uso"""
        return self.reto_repository.get_by_id(reto_id)

class GetAllRetosUseCase:
    """Caso de uso para obtener todos los retos"""
    
    def __init__(self, reto_repository: RetoRepository):
        self.reto_repository = reto_repository
    
    def execute(self) -> List[Reto]:
        """Ejecutar el caso de uso"""
        return self.reto_repository.get_all()

class GetRetosByCategoriaUseCase:
    """Caso de uso para obtener retos por categoría"""
    
    def __init__(self, reto_repository: RetoRepository):
        self.reto_repository = reto_repository
    
    def execute(self, categoria_id: int) -> List[Reto]:
        """Ejecutar el caso de uso"""
        return self.reto_repository.get_by_categoria(categoria_id)

class GetRetosByDificultadUseCase:
    """Caso de uso para obtener retos por dificultad"""
    
    def __init__(self, reto_repository: RetoRepository):
        self.reto_repository = reto_repository
    
    def execute(self, dificultad_id: int) -> List[Reto]:
        """Ejecutar el caso de uso"""
        return self.reto_repository.get_by_dificultad(dificultad_id)

class UpdateRetoUseCase:
    """Caso de uso para actualizar un reto"""
    
    def __init__(self, reto_repository: RetoRepository,
                 categoria_repository: CategoriaRepository,
                 dificultad_repository: DificultadRepository):
        self.reto_repository = reto_repository
        self.categoria_repository = categoria_repository
        self.dificultad_repository = dificultad_repository
    
    def execute(self, reto_id: int, titulo: str, descripcion: str, 
                id_dificultad: int, id_categoria: int) -> Reto:
        """Ejecutar el caso de uso"""
        # Validar entrada
        if not titulo or not titulo.strip():
            raise ValueError("El título del reto es requerido")
        
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción del reto es requerida")
        
        if not id_dificultad:
            raise ValueError("La dificultad es requerida")
        
        if not id_categoria:
            raise ValueError("La categoría es requerida")
        
        # Obtener el reto existente
        reto = self.reto_repository.get_by_id(reto_id)
        if not reto:
            raise ValueError("Reto no encontrado")
        
        # Verificar que la categoría existe
        categoria = self.categoria_repository.get_by_id(id_categoria)
        if not categoria:
            raise ValueError("Categoría no encontrada")
        
        # Verificar que la dificultad existe
        dificultad = self.dificultad_repository.get_by_id(id_dificultad)
        if not dificultad:
            raise ValueError("Dificultad no encontrada")
        
        # Actualizar la entidad
        reto.update_titulo(titulo.strip())
        reto.update_descripcion(descripcion.strip())
        reto.update_dificultad(id_dificultad)
        reto.update_categoria(id_categoria)
        
        # Guardar en el repositorio
        return self.reto_repository.update(reto)

class DeleteRetoUseCase:
    """Caso de uso para eliminar un reto"""
    
    def __init__(self, reto_repository: RetoRepository):
        self.reto_repository = reto_repository
    
    def execute(self, reto_id: int) -> bool:
        """Ejecutar el caso de uso"""
        # Verificar que el reto existe
        reto = self.reto_repository.get_by_id(reto_id)
        if not reto:
            raise ValueError("Reto no encontrado")
        
        # Eliminar del repositorio
        return self.reto_repository.delete(reto_id) 