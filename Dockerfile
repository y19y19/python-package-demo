FROM python:3.11-slim

WORKDIR /app

# System deps for torch (kept minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only what's needed to resolve dependencies first, so Docker can
# cache this layer separately from your actual source code changes
COPY pyproject.toml .
COPY src/ ./src/
COPY api/ ./api/

# Runtime-only install — no [dev] group, so pytest/pylint/black/httpx
# don't bloat the production image
RUN pip install --no-cache-dir .

# Pre-download the model into the image so cold-start doesn't hit HF at runtime
RUN python -c "from src.summarizer import get_pipeline; get_pipeline()"

EXPOSE 8000
CMD ["uvicorn", "api.api:app", "--host", "0.0.0.0", "--port", "8000"]