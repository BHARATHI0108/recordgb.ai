from fastapi import APIRouter

router = APIRouter()

@router.get("/admin/stats")
def get_stats():

    return {
        "users": 120,
        "records_generated": 340
    }