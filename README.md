# 📚 Sistema de Gestión de Libros

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

Una aplicación web completa para la gestión de una biblioteca personal, desarrollada con FastAPI en el backend y React en el frontend.

## 🚀 Características

- **CRUD completo** de libros
- Interfaz de usuario intuitiva y responsiva
- API RESTful con validación de datos
- Documentación interactiva de la API (Swagger UI)
- Configuración CORS para desarrollo

## 🛠️ Tecnologías

### Backend
- Python 3.x
- FastAPI
- Pydantic
- Uvicorn
- SQLite (base de datos incluida)

### Frontend
- React
- React Router
- Vite
- Tailwind CSS (opcional, si lo estás usando)
- Axios para peticiones HTTP

## 📦 Instalación

### Requisitos previos
- Python 3.8+
- Node.js 16+
- npm o yarn

### Configuración del Backend

1. Clonar el repositorio:
   ```bash
   git clone [URL_DEL_REPOSITORIO]
   cd book_api
   ```

2. Crear y activar un entorno virtual (recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: .\venv\Scripts\activate
   ```

3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Iniciar el servidor de desarrollo:
   ```bash
   uvicorn main:app --reload
   ```
   La API estará disponible en `http://localhost:8000`
   Documentación interactiva: `http://localhost:8000/docs`

### Configuración del Frontend

1. Navegar al directorio del frontend:
   ```bash
   cd book-frontend
   ```

2. Instalar dependencias:
   ```bash
   npm install
   # o
   yarn install
   ```

3. Iniciar la aplicación de desarrollo:
   ```bash
   npm run dev
   # o
   yarn dev
   ```
   La aplicación estará disponible en `http://localhost:5173`

## 📚 Uso

1. **Ver todos los libros**: Navega a la página principal para ver la lista de libros.
2. **Agregar un libro**: Haz clic en "Agregar Libro" y completa el formulario.
3. **Editar un libro**: Haz clic en el ícono de editar junto al libro que deseas modificar.
4. **Eliminar un libro**: Haz clic en el ícono de eliminar junto al libro que deseas eliminar.

## 🌐 API Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET    | /books | Obtener todos los libros |
| GET    | /books/{id} | Obtener un libro por ID |
| POST   | /books | Crear un nuevo libro |
| PUT    | /books/{id} | Actualizar un libro existente |
| DELETE | /books/{id} | Eliminar un libro |

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más información.

## 🤝 Contribución

Las contribuciones son bienvenidas. Por favor, lee las directrices de contribución antes de enviar un pull request.

## 📧 Contacto

Tu nombre - [@tu_twitter](https://twitter.com/tu_twitter) - tu@email.com

---

<div align="center">
  Hecho con ❤️ por Daniela López C
</div>
