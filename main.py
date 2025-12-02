# main.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List

# Importar el middleware para CORS (necesario para la conexión con React)
from fastapi.middleware.cors import CORSMiddleware 

# ---------------------------------------------
# 1. MODELO DE DATOS (Pydantic)
# Define la estructura del libro, usada para validar requests y responses.
# ---------------------------------------------
class Book(BaseModel):
    # ID es opcional en la entrada, pero la API lo asignará
    id: Optional[int] = Field(None, description="ID autoincremental del libro") 
    title: str = Field(..., min_length=1, description="Título del libro, obligatorio")
    author: str = Field(..., min_length=1, description="Autor del libro, obligatorio")
    year: Optional[int] = Field(None, ge=1000, le=2025, description="Año de publicación (opcional)")
    genre: Optional[str] = Field(None, description="Género del libro (opcional)")

# ---------------------------------------------
# 2. INICIALIZACIÓN DE LA APLICACIÓN Y DB (En memoria)
# ---------------------------------------------
app = FastAPI(
    title="Book CRUD API",
    description="API RESTful para gestionar una colección de libros",
    version="1.0.0"
)

# Simulación de la "Base de Datos" (Lista en memoria)
books_db: List[Book] = []
next_id = 1

# ---------------------------------------------
# 3. CONFIGURACIÓN DE CORS
# Permite que el Frontend (puerto 3000) pueda acceder a esta API (puerto 8000).
# ---------------------------------------------
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],    # Permite GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],
)

# ---------------------------------------------
# 4. ENDPOINTS CRUD
# ---------------------------------------------

# --- C (CREATE): POST /books ---
@app.post("/books", response_model=Book, status_code=201)
async def create_book(book: Book):
    """Crea un nuevo libro y le asigna un ID único."""
    global next_id
    
    # Asignar ID
    book.id = next_id
    books_db.append(book)
    next_id += 1
    
    return book

# --- R (READ ALL): GET /books ---
@app.get("/books", response_model=List[Book])
async def get_all_books():
    """Obtiene la lista completa de todos los libros."""
    return books_db

# --- R (READ ONE): GET /books/{id} ---
@app.get("/books/{book_id}", response_model=Book)
async def get_book(book_id: int):
    """Obtiene los detalles de un libro específico por su ID."""
    book = next((b for b in books_db if b.id == book_id), None)
    
    # Manejo de error 404
    if book is None:
        raise HTTPException(status_code=404, detail=f"Libro con ID {book_id} no encontrado")
        
    return book

# --- U (UPDATE): PUT /books/{id} ---
@app.put("/books/{book_id}", response_model=Book)
async def update_book(book_id: int, updated_book: Book):
    """Actualiza la información de un libro existente."""
    book_index = next((i for i, b in enumerate(books_db) if b.id == book_id), -1)
    
    # Manejo de error 404
    if book_index == -1:
        raise HTTPException(status_code=404, detail=f"Libro con ID {book_id} no encontrado para actualizar")

    # Actualizar el libro, manteniendo el ID original
    updated_book.id = book_id
    books_db[book_index] = updated_book
    
    return updated_book

# --- D (DELETE): DELETE /books/{id} ---
@app.delete("/books/{book_id}", status_code=204)
async def delete_book(book_id: int):
    """Elimina un libro de la colección por su ID."""
    global books_db
    initial_count = len(books_db)
    
    # Filtrar para crear la nueva lista sin el libro a eliminar
    books_db = [b for b in books_db if b.id != book_id]

    # Manejo de error 404
    if len(books_db) == initial_count:
        raise HTTPException(status_code=404, detail=f"Libro con ID {book_id} no encontrado para eliminar")
    
    # Retorna 204 No Content por ser una eliminación exitosa
    return

# Ejecución: uvicorn main:app --reload