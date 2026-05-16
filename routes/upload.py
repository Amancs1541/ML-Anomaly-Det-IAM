from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from services.parser import parse_file
from services.validator import validate_dataset
from services.mapper import auto_map_columns
from services.transformer import transform_dataset
from services.features import generate_features

router = APIRouter()


@router.post("/upload")
async def upload_dataset(
    file: UploadFile = File(...)
):

    df = await parse_file(file)

    validate_dataset(df)

    df = auto_map_columns(df)

    df = transform_dataset(df)

    df = generate_features(df)

    return {
        "message": "Dataset processed successfully",
        "rows": len(df),
        "columns": list(df.columns),
        "preview": df.head(5).to_dict(
            orient="records"
        )
    }