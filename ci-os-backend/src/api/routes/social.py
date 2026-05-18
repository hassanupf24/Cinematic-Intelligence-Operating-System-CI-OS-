from fastapi import APIRouter

router = APIRouter()

@router.get("/{user_id}/clusters")
async def get_taste_clusters(user_id: str):
    return {"user_id": user_id, "message": "Taste clusters endpoint"}
