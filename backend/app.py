from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.upload import router

app = FastAPI()

# 🔥 MUST BE BEFORE include_router
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://refactored-palm-tree-jj9g7xjvrjjgfjqqp-3000.app.github.dev"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "IAM Anomaly Detection Running"}