import pytest
from src.summarizer import summarize


def test_summarize_returns_shorter_text():
    long_text = (
        "The Large Hadron Collider is the world's largest particle accelerator. "
        "It was built by CERN and is used to study fundamental particles. "
        "Physicists use it to search for new physics beyond the Standard Model, "
        "including studies of the Higgs boson and searches for dark matter candidates. "
        "The collider spans a 27 kilometer ring beneath the border of France and Switzerland."
    )
    summary = summarize(long_text)
    assert isinstance(summary, str)
    assert len(summary) > 0
    assert len(summary.split()) < len(long_text.split())


def test_summarize_rejects_empty_text() -> None:
    with pytest.raises(ValueError):
        summarize("")


def test_summarize_rejects_short_text() -> None:
    with pytest.raises(ValueError):
        summarize("too short")
