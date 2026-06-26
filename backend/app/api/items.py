from fastapi import APIRouter, HTTPException

from app.mocks.data import MOCK_ITEMS
from app.schemas.item import Item

router = APIRouter(tags=["items"])


@router.get("/items", response_model=list[Item])
def list_items() -> list[Item]:
    """Sample resource served from static mock data so the frontend is unblocked from hour one."""
    return MOCK_ITEMS


@router.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    for item in MOCK_ITEMS:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
