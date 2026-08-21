"""Text summarization using a Hugging Face pipeline."""

from functools import lru_cache
from transformers import pipeline, Pipeline


MODEL_NAME = "sshleifer/distilbart-cnn-12-6"


@lru_cache(maxsize=1)
def get_pipeline() -> Pipeline:
    """Load the summarization pipeline once and cache it.

    lru_cache means the ~1GB model only loads into memory on first call,
    not on import — important for fast test collection and fast API startup.
    """
    return pipeline("summarization", model=MODEL_NAME)


def summarize(text: str, max_length: int = 130, min_length: int = 30) -> str:
    """Summarize a block of text.

    Args:
        text: The paragraph(s) to summarize.
        max_length: Max tokens in the summary.
        min_length: Min tokens in the summary.

    Returns:
        The summary as a string.

    Raises:
        ValueError: if text is empty or too short to summarize meaningfully.
    """
    if not text or not text.strip():
        raise ValueError("text must be non-empty")
    if len(text.split()) < 10:
        raise ValueError("text must be at least ~10 words to summarize")

    summarizer = get_pipeline()
    result = summarizer(
        text, max_length=max_length, min_length=min_length, do_sample=False
    )
    return result[0]["summary_text"]
