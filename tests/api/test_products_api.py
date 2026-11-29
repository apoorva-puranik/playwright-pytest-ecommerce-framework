"""API tests on dummyjson.com using Playwright's built-in HTTP client (no browser needed).
The `api` fixture comes from conftest.py."""

import pytest
from jsonschema import validate
from playwright.sync_api import APIRequestContext

from tests.api.schemas import PRODUCT_LIST_SCHEMA, PRODUCT_SCHEMA

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_get_single_product(api: APIRequestContext):
    response = api.get("/products/1")

    assert response.status == 200
    body = response.json()
    validate(instance=body, schema=PRODUCT_SCHEMA)
    assert body["id"] == 1


@pytest.mark.regression
@pytest.mark.parametrize("limit", [1, 5, 10])
def test_list_products_respects_limit(api: APIRequestContext, limit):
    response = api.get("/products", params={"limit": limit})

    assert response.status == 200
    body = response.json()
    validate(instance=body, schema=PRODUCT_LIST_SCHEMA)
    assert len(body["products"]) == limit


@pytest.mark.regression
def test_search_returns_matching_products(api: APIRequestContext):
    response = api.get("/products/search", params={"q": "phone"})

    assert response.status == 200
    products = response.json()["products"]
    assert len(products) > 0
    for product in products:
        text = (product["title"] + " " + product["description"]).lower()
        assert "phone" in text, f"'{product['title']}' does not mention 'phone'"


@pytest.mark.regression
def test_unknown_product_returns_404(api: APIRequestContext):
    response = api.get("/products/999999")

    assert response.status == 404
    assert "not found" in response.json()["message"]


@pytest.mark.regression
def test_add_product(api: APIRequestContext):
    new_product = {"title": "Tosca to Playwright Mug", "price": 9.5}

    response = api.post("/products/add", data=new_product)

    # dummyjson simulates the create: it returns the new product but does not store it
    assert response.status == 201
    body = response.json()
    assert body["title"] == new_product["title"]
    assert body["price"] == new_product["price"]
    assert "id" in body
