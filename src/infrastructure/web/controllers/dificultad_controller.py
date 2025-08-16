from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.application.use_cases.dificultad_use_cases import (
    CreateDificultadUseCase,
    GetDificultadUseCase,
    GetAllDificultadesUseCase,
    UpdateDificultadUseCase,
    DeleteDificultadUseCase
)
from src.infrastructure.database.database import database
from src.infrastructure.database.repositories.sqlalchemy_dificultad_repository import SQLAlchemyDificultadRepository

dificultad_bp = Blueprint('dificultad', __name__, url_prefix='/dificultades')

def _get_repository():
    """Obtener instancia del repositorio"""
    session = database.get_session()
    return SQLAlchemyDificultadRepository(session), session

@dificultad_bp.route('/')
def index():
    """Listar todas las dificultades"""
    try:
        repository, session = _get_repository()
        use_case = GetAllDificultadesUseCase(repository)
        dificultades = use_case.execute()
        
        return render_template('dificultad/index.html', dificultades=dificultades)
    except Exception as e:
        flash(f'Error al cargar dificultades: {str(e)}', 'error')
        return render_template('dificultad/index.html', dificultades=[])
    finally:
        database.close_session(session)

@dificultad_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear una nueva dificultad"""
    if request.method == 'POST':
        try:
            repository, session = _get_repository()
            use_case = CreateDificultadUseCase(repository)
            
            nombre = request.form.get('nombre')
            dificultad = use_case.execute(nombre)
            
            flash('Dificultad creada exitosamente!', 'success')
            return redirect(url_for('dificultad.index'))
            
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            flash(f'Error al crear dificultad: {str(e)}', 'error')
        finally:
            database.close_session(session)
    
    return render_template('dificultad/crear.html')

@dificultad_bp.route('/editar/<int:dificultad_id>', methods=['GET', 'POST'])
def editar(dificultad_id):
    """Editar una dificultad existente"""
    try:
        repository, session = _get_repository()
        
        if request.method == 'POST':
            try:
                use_case = UpdateDificultadUseCase(repository)
                nombre = request.form.get('nombre')
                dificultad = use_case.execute(dificultad_id, nombre)
                
                flash('Dificultad actualizada exitosamente!', 'success')
                return redirect(url_for('dificultad.index'))
                
            except ValueError as e:
                flash(str(e), 'error')
            except Exception as e:
                flash(f'Error al actualizar dificultad: {str(e)}', 'error')
        
        # GET: Mostrar formulario con datos actuales
        get_use_case = GetDificultadUseCase(repository)
        dificultad = get_use_case.execute(dificultad_id)
        
        if not dificultad:
            flash('Dificultad no encontrada', 'error')
            return redirect(url_for('dificultad.index'))
        
        return render_template('dificultad/editar.html', dificultad=dificultad)
        
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('dificultad.index'))
    finally:
        database.close_session(session)

@dificultad_bp.route('/eliminar/<int:dificultad_id>', methods=['POST'])
def eliminar(dificultad_id):
    """Eliminar una dificultad"""
    try:
        repository, session = _get_repository()
        use_case = DeleteDificultadUseCase(repository)
        
        success = use_case.execute(dificultad_id)
        
        if success:
            flash('Dificultad eliminada exitosamente!', 'success')
        else:
            flash('Error al eliminar la dificultad', 'error')
            
    except ValueError as e:
        flash(str(e), 'error')
    except Exception as e:
        flash(f'Error al eliminar dificultad: {str(e)}', 'error')
    finally:
        database.close_session(session)
    
    return redirect(url_for('dificultad.index')) 