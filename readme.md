# Sistema de Retos - Clean Architecture

Proyecto realizado en Flask siguiendo los principios de **Clean Architecture** de Robert C. Martin (Uncle Bob). Utiliza ORM SQLAlchemy, Blueprints para modularización, y soporta PostgreSQL con variables de entorno o SQLite como fallback.

## 🏗️ Clean Architecture

Este proyecto implementa correctamente las **4 capas de Clean Architecture**:

### 1. **Entities (Domain Layer)**
- Contiene las entidades de negocio puras
- No dependen de frameworks externos
- Representan las reglas de negocio fundamentales

### 2. **Use Cases (Application Layer)**
- Contiene la lógica de aplicación
- Orquestan las entidades para realizar operaciones de negocio
- No dependen de la infraestructura

### 3. **Interface Adapters (Infrastructure Layer)**
- **Controllers**: Manejan las peticiones HTTP
- **Repositories**: Implementan el acceso a datos
- **Presenters**: Formatean datos para la UI

### 4. **Frameworks & Drivers (Infrastructure Layer)**
- **Web Framework**: Flask
- **Database**: SQLAlchemy + PostgreSQL/SQLite
- **UI**: Templates HTML + Bootstrap

## 🎯 Características

- ✅ **Clean Architecture**: Separación clara de responsabilidades
- ✅ **Dependency Inversion**: Las capas internas no dependen de las externas
- ✅ **Flask + SQLAlchemy**: Framework web con ORM
- ✅ **Blueprints**: Modularización de rutas
- ✅ **Bootstrap 5**: Interfaz moderna y responsive
- ✅ **PostgreSQL/SQLite**: Soporte para múltiples bases de datos
- ✅ **Variables de entorno**: Configuración flexible

## 📋 Funcionalidades CRUD

Las operaciones implementadas son:
- **Listar** categorías
- **Agregar** nueva categoría
- **Modificar** categoría existente
- **Eliminar** categoría

## 🗄️ Modelos

### Categoria
- `id` (Integer, Primary Key)
- `nombre` (String, Unique, Required)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Dificultad
- `id` (Integer, Primary Key)  
- `nombre` (String, Unique, Required)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Reto
- `id` (Integer, Primary Key)
- `titulo` (String, Required)
- `descripcion` (Text, Required)
- `id_dificultad` (Foreign Key → Dificultad)
- `id_categoria` (Foreign Key → Categoria)
- `created_at` (DateTime)
- `updated_at` (DateTime)

## 🚀 Instalación

1. **Clonar el repositorio**
```bash
git clone <url-del-repositorio>
cd retos_clean_arquitecture
```

2. **Crear entorno virtual**
```bash
python -m venv env
source env/bin/activate  # En Windows: env\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno (opcional)**
Crear un archivo `.env` en la raíz del proyecto:
```env
DATABASE_URL=postgresql://username:password@localhost:5432/retos_db
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```

Si no se configuran variables de entorno, la aplicación usará SQLite por defecto.

5. **Ejecutar la aplicación**
```bash
python app.py
```

La aplicación estará disponible en `http://localhost:5000`

## 📁 Estructura del Proyecto (Clean Architecture)

```
retos_clean_arquitecture/
├── src/
│   ├── domain/                    # 🎯 Entities Layer
│   │   ├── entities/
│   │   │   └── categoria.py       # Entidad de dominio Categoria
│   │   └── repositories/
│   │       └── categoria_repository.py  # Repositorio abstracto
│   │
│   ├── application/               # 🔧 Use Cases Layer
│   │   └── use_cases/
│   │       └── categoria_use_cases.py   # Casos de uso CRUD
│   │
│   └── infrastructure/            # 🏗️ Interface Adapters & Frameworks
│       ├── database/
│       │   ├── database.py        # Configuración de BD
│       │   ├── models/
│       │   │   └── categoria_model.py   # Modelo SQLAlchemy
│       │   └── repositories/
│       │       └── sqlalchemy_categoria_repository.py  # Implementación BD
│       └── web/
│           ├── controllers/
│           │   └── categoria_controller.py  # Controladores Flask
│           └── templates/
│               ├── base.html
│               └── categoria/
│                   ├── index.html
│                   ├── crear.html
│                   └── editar.html
│
├── app.py                         # Punto de entrada
├── config.py                      # Configuración
├── requirements.txt               # Dependencias
└── README.md
```

## 🔄 Flujo de Clean Architecture

```
HTTP Request → Controller → Use Case → Repository → Database
                ↓
            Template ← Entity ← Use Case ← Repository ← Database
                ↓
            HTTP Response
```

### Ejemplo: Crear Categoría
1. **Controller** recibe POST `/categorias/crear`
2. **Use Case** `CreateCategoriaUseCase` ejecuta lógica de negocio
3. **Repository** `SQLAlchemyCategoriaRepository` persiste en BD
4. **Entity** `Categoria` mantiene reglas de negocio
5. **Response** retorna resultado al usuario

## 🛠️ Uso

### Categorías

1. **Listar categorías**: `GET /categorias/`
2. **Crear categoría**: `GET/POST /categorias/crear`
3. **Editar categoría**: `GET/POST /categorias/editar/<id>`
4. **Eliminar categoría**: `POST /categorias/eliminar/<id>`

### Dificultades

1. **Listar dificultades**: `GET /dificultades/`
2. **Crear dificultad**: `GET/POST /dificultades/crear`
3. **Editar dificultad**: `GET/POST /dificultades/editar/<id>`
4. **Eliminar dificultad**: `POST /dificultades/eliminar/<id>`

### Retos

1. **Listar retos**: `GET /retos/`
2. **Crear reto**: `GET/POST /retos/crear`
3. **Editar reto**: `GET/POST /retos/editar/<id>`
4. **Eliminar reto**: `POST /retos/eliminar/<id>`

## 🧪 Ventajas de Clean Architecture

- ✅ **Testabilidad**: Fácil testing de cada capa independientemente
- ✅ **Independencia de Frameworks**: El dominio no depende de Flask/SQLAlchemy
- ✅ **Independencia de UI**: La lógica de negocio no depende de templates
- ✅ **Independencia de Base de Datos**: Fácil cambio de PostgreSQL a SQLite
- ✅ **Independencia de Agentes Externos**: El dominio no conoce APIs externas
- ✅ **Mantenibilidad**: Cambios en una capa no afectan otras
- ✅ **Escalabilidad**: Fácil agregar nuevas funcionalidades

## 🛠️ Tecnologías Utilizadas

- **Backend**: Flask, SQLAlchemy
- **Frontend**: Bootstrap 5, Font Awesome
- **Base de datos**: PostgreSQL, SQLite
- **Arquitectura**: Clean Architecture (Robert C. Martin)
- **Patrones**: Repository Pattern, Use Case Pattern, Dependency Injection





