# README.md

## Crear proyecto
```bash
mkdir people-api
cd people-api

poetry init -n
poetry add sanic motor pydantic python-dotenv email-validator pymongo

mkdir -p app/routes
touch app/__init__.py app/routes/__init__.py
touch app/config.py app/db.py app/main.py app/models.py app/utils.py app/routes/people.py
touch .env README.md
```text

## Ejecutar MongoDB
Asegúrate de tener MongoDB activo en:
`mongodb://localhost:27017`

## Instalar dependencias
```bash
poetry install
```text

## Ejecutar la app
```bash
poetry run python app/main.py
```text

## Endpoints

### Healthcheck
```bash
curl http://localhost:8000/
```text

### Crear persona
```bash
curl -X POST http://localhost:8000/people/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Perez",
    "age": 30,
    "email": "juan@example.com"
  }'
```text

### Listar personas
```bash
curl http://localhost:8000/people/
```text

### Obtener persona por ID
```bash
curl http://localhost:8000/people/<id>
```text

### Actualizar persona
```bash
curl -X PUT http://localhost:8000/people/<id> \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Actualizado",
    "age": 31
  }'
```text

### Eliminar persona
```bash
curl -X DELETE http://localhost:8000/people/<id>
```text
