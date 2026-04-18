from __future__ import annotations

from functools import cached_property

from app.core.config import settings
from app.services.text_utils import normalize_whitespace, split_into_sentences


class Summarizer:
    def generate(self, text: str, clauses: list[dict], filename: str) -> dict:
        if settings.use_transformer_summary:
            transformer_summary = self._try_transformer_summary(text)
        else:
            transformer_summary = None

        short_summary = transformer_summary or self._extractive_summary(text, max_sentences=2)
        detailed_summary = self._build_structured_summary(text, clauses, filename)
        key_points = self._build_key_points(clauses)

        return {
            "short_summary": short_summary,
            "detailed_summary": detailed_summary,
            "key_points": key_points,
        }

    @cached_property
    def summary_pipeline(self):
        if not settings.use_transformer_summary:
            return None

        try:
            from transformers import pipeline

            return pipeline("summarization", model=settings.transformer_summary_model)
        except Exception:
            return None

    def _try_transformer_summary(self, text: str) -> str | None:
        if not self.summary_pipeline:
            return None

        truncated = text[:4000]
        try:
            result = self.summary_pipeline(truncated, max_length=150, min_length=50, do_sample=False)
            return result[0]["summary_text"]
        except Exception:
            return None

    def _extractive_summary(self, text: str, max_sentences: int = 2) -> str:
        sentences = split_into_sentences(normalize_whitespace(text))
        selected = sentences[:max_sentences] or [normalize_whitespace(text[:300])]
        return " ".join(selected)

    def _build_structured_summary(self, text: str, clauses: list[dict], filename: str) -> str:
        clause_names = ", ".join(clause["name"] for clause in clauses) or "no target clauses"
        opening = self._extractive_summary(text, max_sentences=3)
        return (
            f"Document: {filename}. "
            f"This agreement primarily covers {clause_names}. "
            f"Key commercial and legal context: {opening}"
        )

    def _build_key_points(self, clauses: list[dict]) -> list[str]:
        if not clauses:
            return ["No target clauses were confidently identified in the uploaded document."]

        return [
            f"{clause['name']}: confidence {int(clause['confidence'] * 100)}%, keywords {', '.join(clause['matched_keywords']) or 'section similarity'}."
            for clause in clauses
        ]

