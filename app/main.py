from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.routers import auth
from fastapi import Depends
from app.services.auth_middleware import verify_api_key
from app.services.usage_logger import log_usage

from app.services.pipeline import HallucinationPipeline


app = FastAPI(
    title="GroundGuard API",
    description="LLM Hallucination Detection Service",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)

pipeline = HallucinationPipeline()


class AnalyzeRequest(BaseModel):
    context: str
    answer: str


@app.get("/")
def root():
    return {"message": "GroundGuard API is running"}
@app.post("/analyze")
def analyze(request: AnalyzeRequest, api_key: str):

    user_key = verify_api_key(api_key)

    result = pipeline.analyze(
        context=request.context,
        answer=request.answer
    )

    log_usage(user_key["id"], "/analyze")

    return result