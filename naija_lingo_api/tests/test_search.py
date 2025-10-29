import pytest
from unittest.mock import AsyncMock, MagicMock
from fastapi import HTTPException
from fastapi.testclient import TestClient
from naija_lingo_api.main import app
from naija_lingo_api.routers.search import get_lingo_collection

client = TestClient(app)

@pytest.mark.asyncio
async def test_search_term_found():
    # Mock the collection and its find method
    mock_collection = MagicMock()
    mock_cursor = MagicMock()
    mock_cursor.to_list = AsyncMock(return_value=[{"term": "Sapa", "meaning": "Broke", "usage": "Sapa hold me"}])
    mock_collection.find = MagicMock(return_value=mock_cursor)

    # Create a dependency override for get_lingo_collection
    async def override_get_lingo_collection():
        return mock_collection

    app.dependency_overrides[get_lingo_collection] = override_get_lingo_collection

    response = client.get("/api/v1/search?term=Sapa")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["term"] == "Sapa"

@pytest.mark.asyncio
async def test_search_term_not_found():
    # Mock the collection and its find method to return an empty list
    mock_collection = MagicMock()
    mock_cursor = MagicMock()
    mock_cursor.to_list = AsyncMock(return_value=[])
    mock_collection.find = MagicMock(return_value=mock_cursor)

    # Create a dependency override for get_lingo_collection
    async def override_get_lingo_collection():
        return mock_collection

    app.dependency_overrides[get_lingo_collection] = override_get_lingo_collection

    response = client.get("/api/v1/search?term=UnknownTerm")
    assert response.status_code == 404
