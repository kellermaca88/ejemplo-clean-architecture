from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.application.use_cases.categoria_use_cases import (
    CreateCategoriaUseCase,
    GetCategoriaUseCase,
    GetAllCategoriasUseCase,
    UpdateCategoriaUseCase,
    DeleteCategoriaUseCase
)
from src.infrastructure.database.database import database
from src.infrastructure.database.repositories.sqlalchemy_categoria_repository import SQLAlchemyCategoriaRepository
from flask import jsonify

categoria_bp = Blueprint('categoria', __name__, url_prefix='/categorias')

def _get_repository():
    """Obtener instancia del repositorio"""
    session = database.get_session()
    return SQLAlchemyCategoriaRepository(session), session

@categoria_bp.route('/')
def index():
    """Listar todas las categorías"""
    try:
        repository, session = _get_repository()
        use_case = GetAllCategoriasUseCase(repository)
        categorias = use_case.execute()
        
        return render_template('categoria/index.html', categorias=categorias)
        
    except Exception as e:
        flash(f'Error al cargar categorías: {str(e)}', 'error')
        return render_template('categoria/index.html', categorias=[])
    finally:
        database.close_session(session)


@categoria_bp.route('api/categorias')
def api_categorias():
    """Listar todas las categorías"""
    try:
        repository, session = _get_repository()
        use_case = GetAllCategoriasUseCase(repository)
        categorias = use_case.execute()
        return jsonify(categorias)
    except Exception as e:
        flash(f'Error al cargar categorías: {str(e)}', 'error')
        return jsonify({'error': str(e)}), 500
    finally:
        database.close_session(session)

@categoria_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear una nueva categoría"""
    if request.method == 'POST':
        try:
            repository, session = _get_repository()
            use_case = CreateCategoriaUseCase(repository)
            
            nombre = request.form.get('nombre')
            categoria = use_case.execute(nombre)
            
            flash('Categoría creada exitosamente!', 'success')
            return redirect(url_for('categoria.index'))
            
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            flash(f'Error al crear categoría: {str(e)}', 'error')
        finally:
            database.close_session(session)
    
    return render_template('categoria/crear.html')

@categoria_bp.route('/editar/<int:categoria_id>', methods=['GET', 'POST'])
def editar(categoria_id):
    """Editar una categoría existente"""
    try:
        repository, session = _get_repository()
        
        if request.method == 'POST':
            try:
                use_case = UpdateCategoriaUseCase(repository)
                nombre = request.form.get('nombre')
                categoria = use_case.execute(categoria_id, nombre)
                
                flash('Categoría actualizada exitosamente!', 'success')
                return redirect(url_for('categoria.index'))
                
            except ValueError as e:
                flash(str(e), 'error')
            except Exception as e:
                flash(f'Error al actualizar categoría: {str(e)}', 'error')
        
        # GET: Mostrar formulario con datos actuales
        get_use_case = GetCategoriaUseCase(repository)
        categoria = get_use_case.execute(categoria_id)
        
        if not categoria:
            flash('Categoría no encontrada', 'error')
            return redirect(url_for('categoria.index'))
        
        return render_template('categoria/editar.html', categoria=categoria)
        
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('categoria.index'))
    finally:
        database.close_session(session)

@categoria_bp.route('/eliminar/<int:categoria_id>', methods=['POST'])
def eliminar(categoria_id):
    """Eliminar una categoría"""
    try:
        repository, session = _get_repository()
        use_case = DeleteCategoriaUseCase(repository)
        
        success = use_case.execute(categoria_id)
        
        if success:
            flash('Categoría eliminada exitosamente!', 'success')
        else:
            flash('Error al eliminar la categoría', 'error')
            
    except ValueError as e:
        flash(str(e), 'error')
    except Exception as e:
        flash(f'Error al eliminar categoría: {str(e)}', 'error')
    finally:
        database.close_session(session)
    
    return redirect(url_for('categoria.index')) 