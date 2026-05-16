from fastapi import APIRouter
from services.pipeline import run_pipeline

router = APIRouter()

@router.get("/process-datasets")
def process_datasets():

    result = run_pipeline()

    return result