from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.application.use_cases.reto_use_cases import (
    CreateRetoUseCase,
    GetRetoUseCase,
    GetAllRetosUseCase,
    UpdateRetoUseCase,
    DeleteRetoUseCase
)
from src.infrastructure.database.database import database
from src.infrastructure.database.repositories.sqlalchemy_reto_repository import SQLAlchemyRetoRepository
from src.infrastructure.database.repositories.sqlalchemy_categoria_repository import SQLAlchemyCategoriaRepository
from src.infrastructure.database.repositories.sqlalchemy_dificultad_repository import SQLAlchemyDificultadRepository

reto_bp = Blueprint('reto', __name__, url_prefix='/retos')

def _get_repositories():
    """Obtener instancias de los repositorios"""
    session = database.get_session()
    return (
        SQLAlchemyRetoRepository(session),
        SQLAlchemyCategoriaRepository(session),
        SQLAlchemyDificultadRepository(session),
        session
    )

@reto_bp.route('/')
def index():
    """Listar todos los retos"""
    try:
        reto_repo, categoria_repo, dificultad_repo, session = _get_repositories()
        use_case = GetAllRetosUseCase(reto_repo)
        retos = use_case.execute()
        
        # Obtener categorías y dificultades para mostrar nombres
        categorias = {c.id: c.nombre for c in categoria_repo.get_all()}
        dificultades = {d.id: d.nombre for d in dificultad_repo.get_all()}
        
        return render_template('reto/index.html', 
                             retos=retos, 
                             categorias=categorias, 
                             dificultades=dificultades)
    except Exception as e:
        flash(f'Error al cargar retos: {str(e)}', 'error')
        return render_template('reto/index.html', retos=[], categorias={}, dificultades={})
    finally:
        database.close_session(session)

@reto_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear un nuevo reto"""
    try:
        reto_repo, categoria_repo, dificultad_repo, session = _get_repositories()
        
        if request.method == 'POST':
            try:
                use_case = CreateRetoUseCase(reto_repo, categoria_repo, dificultad_repo)
                
                titulo = request.form.get('titulo')
                descripcion = request.form.get('descripcion')
                id_dificultad = int(request.form.get('id_dificultad'))
                id_categoria = int(request.form.get('id_categoria'))
                
                reto = use_case.execute(titulo, descripcion, id_dificultad, id_categoria)
                
                flash('Reto creado exitosamente!', 'success')
                return redirect(url_for('reto.index'))
                
            except ValueError as e:
                flash(str(e), 'error')
            except Exception as e:
                flash(f'Error al crear reto: {str(e)}', 'error')
        
        # GET: Mostrar formulario con opciones
        categorias = categoria_repo.get_all()
        dificultades = dificultad_repo.get_all()
        
        return render_template('reto/crear.html', 
                             categorias=categorias, 
                             dificultades=dificultades)
        
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('reto.index'))
    finally:
        database.close_session(session)

@reto_bp.route('/editar/<int:reto_id>', methods=['GET', 'POST'])
def editar(reto_id):
    """Editar un reto existente"""
    try:
        reto_repo, categoria_repo, dificultad_repo, session = _get_repositories()
        
        if request.method == 'POST':
            try:
                use_case = UpdateRetoUseCase(reto_repo, categoria_repo, dificultad_repo)
                
                titulo = request.form.get('titulo')
                descripcion = request.form.get('descripcion')
                id_dificultad = int(request.form.get('id_dificultad'))
                id_categoria = int(request.form.get('id_categoria'))
                
                reto = use_case.execute(reto_id, titulo, descripcion, id_dificultad, id_categoria)
                
                flash('Reto actualizado exitosamente!', 'success')
                return redirect(url_for('reto.index'))
                
            except ValueError as e:
                flash(str(e), 'error')
            except Exception as e:
                flash(f'Error al actualizar reto: {str(e)}', 'error')
        
        # GET: Mostrar formulario con datos actuales
        get_use_case = GetRetoUseCase(reto_repo)
        reto = get_use_case.execute(reto_id)
        
        if not reto:
            flash('Reto no encontrado', 'error')
            return redirect(url_for('reto.index'))
        
        categorias = categoria_repo.get_all()
        dificultades = dificultad_repo.get_all()
        
        return render_template('reto/editar.html', 
                             reto=reto,
                             categorias=categorias, 
                             dificultades=dificultades)
        
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('reto.index'))
    finally:
        database.close_session(session)

@reto_bp.route('/eliminar/<int:reto_id>', methods=['POST'])
def eliminar(reto_id):
    """Eliminar un reto"""
    try:
        reto_repo, _, _, session = _get_repositories()
        use_case = DeleteRetoUseCase(reto_repo)
        
        success = use_case.execute(reto_id)
        
        if success:
            flash('Reto eliminado exitosamente!', 'success')
        else:
            flash('Error al eliminar el reto', 'error')
            
    except ValueError as e:
        flash(str(e), 'error')
    except Exception as e:
        flash(f'Error al eliminar reto: {str(e)}', 'error')
    finally:
        database.close_session(session)
    
    return redirect(url_for('reto.index')) 