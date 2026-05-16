from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {
        "status": "running",
        "service": "IAM UEBA Backend"
    }