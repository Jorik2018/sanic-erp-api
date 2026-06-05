# app/routes/people.py
from bson import ObjectId
from sanic import Blueprint, Request, json
from sanic.exceptions import BadRequest, NotFound

from app.db import people_collection
from app.models import PersonCreate, PersonUpdate
from app.utils import serialize_person, is_valid_object_id

people_bp = Blueprint("people", url_prefix="/people")


@people_bp.get("/")
async def list_people(request: Request):
    people = []
    async for person in people_collection.find():
        people.append(serialize_person(person))
    return json(people)


@people_bp.get("/<person_id:str>")
async def get_person(request: Request, person_id: str):
    if not is_valid_object_id(person_id):
        raise BadRequest("ID inválido")

    person = await people_collection.find_one({"_id": ObjectId(person_id)})
    if not person:
        raise NotFound("Persona no encontrada")

    return json(serialize_person(person))


@people_bp.post("/")
async def create_person(request: Request):
    data = PersonCreate.model_validate(request.json)

    exists = await people_collection.find_one({"email": data.email})
    if exists:
        raise BadRequest("El email ya existe")

    result = await people_collection.insert_one(data.model_dump())
    created = await people_collection.find_one({"_id": result.inserted_id})

    return json(serialize_person(created), status=201)


@people_bp.put("/<person_id:str>")
async def update_person(request: Request, person_id: str):
    if not is_valid_object_id(person_id):
        raise BadRequest("ID inválido")

    data = PersonUpdate.model_validate(request.json)
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}

    if not update_data:
        raise BadRequest("No hay campos para actualizar")

    if "email" in update_data:
        exists = await people_collection.find_one({
            "email": update_data["email"],
            "_id": {"$ne": ObjectId(person_id)}
        })
        if exists:
            raise BadRequest("El email ya existe")

    result = await people_collection.update_one(
        {"_id": ObjectId(person_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise NotFound("Persona no encontrada")

    updated = await people_collection.find_one({"_id": ObjectId(person_id)})
    return json(serialize_person(updated))


@people_bp.delete("/<person_id:str>")
async def delete_person(request: Request, person_id: str):
    if not is_valid_object_id(person_id):
        raise BadRequest("ID inválido")

    result = await people_collection.delete_one({"_id": ObjectId(person_id)})

    if result.deleted_count == 0:
        raise NotFound("Persona no encontrada")

    return json({"message": "Persona eliminada"})
