from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    """Liveness probe used by deploy platforms and the frontend connectivity check."""
    return {"status": "ok"}
