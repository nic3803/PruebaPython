# FastAPI Simple CRUD (In-Memory)

Proyecto mínimo en FastAPI con un CRUD hardcodeado (en memoria) para probar rápido.

## Requisitos
- Python 3.10+
- pip

## Instalación
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar
```bash
uvicorn app.main:app --reload
```

- Docs interactivas: http://127.0.0.1:8000/docs
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## Endpoints
- `GET /items` → lista todos los items
- `GET /items/{id}` → obtiene un item por id
- `POST /items` → crea un item
- `PUT /items/{id}` → actualiza un item
- `DELETE /items/{id}` → elimina un item

## Ejemplos rápidos (cURL)
```bash
# Crear
curl -X POST http://127.0.0.1:8000/items -H "Content-Type: application/json"          -d '{"name":"Café","description":"Tostado","price":1200.5}'

# Listar
curl http://127.0.0.1:8000/items

# Obtener por id
curl http://127.0.0.1:8000/items/1

# Actualizar
curl -X PUT http://127.0.0.1:8000/items/1 -H "Content-Type: application/json"          -d '{"price":999.99}'

# Eliminar
curl -X DELETE http://127.0.0.1:8000/items/1
```