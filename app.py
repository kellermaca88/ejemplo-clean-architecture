from flask import Flask
from src.infrastructure.database.database import database
from src.infrastructure.web.controllers.categoria_controller import categoria_bp
from src.infrastructure.web.controllers.dificultad_controller import dificultad_bp
from src.infrastructure.web.controllers.reto_controller import reto_bp
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def create_app():
    """Factory function para crear la aplicación Flask"""
    app = Flask(__name__)
    
    # Configuración
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    
    # Configurar templates
    app.template_folder = 'src/infrastructure/web/templates'
    
    # Registrar blueprints
    app.register_blueprint(categoria_bp)
    app.register_blueprint(dificultad_bp)
    app.register_blueprint(reto_bp)
    
    # Ruta principal
    @app.route('/')
    def index():
        return app.redirect('/categorias/')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True) 