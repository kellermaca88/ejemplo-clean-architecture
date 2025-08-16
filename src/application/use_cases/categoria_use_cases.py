from typing import List, Optional
from src.domain.entities.categoria import Categoria
from src.domain.repositories.categoria_repository import CategoriaRepository

class CreateCategoriaUseCase:
    """Caso de uso para crear una categoría"""
    
    def __init__(self, categoria_repository: CategoriaRepository):
        self.categoria_repository = categoria_repository
    
    def execute(self, nombre: str) -> Categoria:
        """Ejecutar el caso de uso"""
        # Validar entrada
        if not nombre or not nombre.strip():
            raise ValueError("El nombre de la categoría es requerido")
        
        nombre = nombre.strip()
        
        # Verificar si ya existe una categoría con ese nombre
        existing_categoria = self.categoria_repository.get_by_nombre(nombre)
        if existing_categoria:
            raise ValueError("Ya existe una categoría con ese nombre")
        
        # Crear la entidad
        categoria = Categoria(id=None, nombre=nombre)
        
        # Guardar en el repositorio
        return self.categoria_repository.save(categoria)

class GetCategoriaUseCase:
    """Caso de uso para obtener una categoría por ID"""
    
    def __init__(self, categoria_repository: CategoriaRepository):
        self.categoria_repository = categoria_repository
    
    def execute(self, categoria_id: int) -> Optional[Categoria]:
        """Ejecutar el caso de uso"""
        return self.categoria_repository.get_by_id(categoria_id)

class GetAllCategoriasUseCase:
    """Caso de uso para obtener todas las categorías"""
    
    def __init__(self, categoria_repository: CategoriaRepository):
        self.categoria_repository = categoria_repository
    
    def execute(self) -> List[Categoria]:
        """Ejecutar el caso de uso"""
        return self.categoria_repository.get_all()

class UpdateCategoriaUseCase:
    """Caso de uso para actualizar una categoría"""
    
    def __init__(self, categoria_repository: CategoriaRepository):
        self.categoria_repository = categoria_repository
    
    def execute(self, categoria_id: int, nombre: str) -> Categoria:
        """Ejecutar el caso de uso"""
        # Validar entrada
        if not nombre or not nombre.strip():
            raise ValueError("El nombre de la categoría es requerido")
        
        nombre = nombre.strip()
        
        # Obtener la categoría existente
        categoria = self.categoria_repository.get_by_id(categoria_id)
        if not categoria:
            raise ValueError("Categoría no encontrada")
        
        # Verificar si ya existe otra categoría con ese nombre
        existing_categoria = self.categoria_repository.get_by_nombre(nombre)
        if existing_categoria and existing_categoria.id != categoria_id:
            raise ValueError("Ya existe una categoría con ese nombre")
        
        # Actualizar la entidad
        categoria.update_nombre(nombre)
        
        # Guardar en el repositorio
        return self.categoria_repository.update(categoria)

class DeleteCategoriaUseCase:
    """Caso de uso para eliminar una categoría"""
    
    def __init__(self, categoria_repository: CategoriaRepository):
        self.categoria_repository = categoria_repository
    
    def execute(self, categoria_id: int) -> bool:
        """Ejecutar el caso de uso"""
        # Verificar que la categoría existe
        categoria = self.categoria_repository.get_by_id(categoria_id)
        if not categoria:
            raise ValueError("Categoría no encontrada")
        
        # Eliminar del repositorio
        return self.categoria_repository.delete(categoria_id) 