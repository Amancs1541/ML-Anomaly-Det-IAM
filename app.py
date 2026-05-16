from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.process import router as process_router
from routes.metrics import router as metrics_router
from routes.anomalies import router as anomalies_router
from routes.health import router as health_router

app = FastAPI(title="IAM UEBA Detection System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(process_router)
app.include_router(metrics_router)
app.include_router(anomalies_router)
app.include_router(health_router)