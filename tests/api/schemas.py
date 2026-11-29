"""JSON schemas = the contract the API promises. jsonschema.validate() fails the test
if a field is missing or has the wrong type."""

PRODUCT_SCHEMA = {
    "type": "object",
    "required": ["id", "title", "description", "category", "price", "rating", "stock"],
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "category": {"type": "string"},
        "price": {"type": "number", "minimum": 0},
        "rating": {"type": "number", "minimum": 0, "maximum": 5},
        "stock": {"type": "integer", "minimum": 0},
    },
}

PRODUCT_LIST_SCHEMA = {
    "type": "object",
    "required": ["products", "total", "skip", "limit"],
    "properties": {
        "products": {"type": "array", "items": PRODUCT_SCHEMA},
        "total": {"type": "integer"},
        "skip": {"type": "integer"},
        "limit": {"type": "integer"},
    },
}
