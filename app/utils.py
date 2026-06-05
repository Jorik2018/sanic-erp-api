# app/utils.py
from bson import ObjectId


def serialize_person(person: dict) -> dict:
    return {
        "id": str(person["_id"]),
        "name": person["name"],
        "age": person["age"],
        "email": person["email"],
    }


def is_valid_object_id(value: str) -> bool:
    return ObjectId.is_valid(value)
