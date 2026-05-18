from fastapi import APIRouter

router = APIRouter()

@router.get("/{user_id}")
async def get_profile(user_id: str):
    return {"user_id": user_id, "message": "User psycho-profile endpoint"}
