import json
from typing import Any, Iterable

from bson import json_util
from pymongo import MongoClient


def get_database():
    client = MongoClient("mongodb://localhost:27017/")
    return client["Projekt_PyMongo"]


DB = get_database()


def serialize_documents(documents: Iterable[Any]) -> str:
    return json_util.dumps(list(documents), indent=2)


def serialize_value(value: Any) -> str:
    return json_util.dumps(value, indent=2)
