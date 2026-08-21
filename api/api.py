"""FastAPI wrapper around the summarizer."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.summarizer import summarize

app = FastAPI(title="Text Summarizer API")


class SummarizeRequest(BaseModel):
    text: str
    max_length: int = 130
    min_length: int = 30


class SummarizeResponse(BaseModel):
    summary: str

@app.get("/")
def root():
    return {"message": "Text Summarizer API. See /docs for usage."}


@app.get("/health")
def health():
    """Used by AWS/load balancers to check the container is alive."""
    return {"status": "ok"}


@app.post("/summarize", response_model=SummarizeResponse)
def summarize_endpoint(request: SummarizeRequest):
    try:
        summary = summarize(request.text, request.max_length, request.min_length)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return SummarizeResponse(summary=summary)