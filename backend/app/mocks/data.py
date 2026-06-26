from app.schemas.item import Item

# Static mock data. Replace with a real data source once the tournament theme is known.
MOCK_ITEMS: list[Item] = [
    Item(id=1, name="Sample Item One", description="A mocked item served from hour one."),
    Item(id=2, name="Sample Item Two", description="Swap this out once the theme is revealed."),
]
