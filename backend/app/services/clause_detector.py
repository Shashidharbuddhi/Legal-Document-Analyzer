from __future__ import annotations

from dataclasses import dataclass

from app.services.text_utils import normalize_whitespace, split_into_sections


@dataclass(frozen=True)
class ClauseDefinition:
    name: str
    keywords: tuple[str, ...]


CLAUSE_DEFINITIONS: tuple[ClauseDefinition, ...] = (
    ClauseDefinition("Indemnity", ("indemnify", "indemnification", "hold harmless", "defend and indemnify")),
    ClauseDefinition("Termination", ("termination", "terminate", "for cause", "for convenience", "notice period")),
    ClauseDefinition("Liability", ("liability", "damages", "limitation of liability", "cap on liability", "consequential damages")),
    ClauseDefinition("Confidentiality", ("confidential", "non-disclosure", "proprietary information", "restricted disclosure")),
    ClauseDefinition("Governing Law", ("governing law", "jurisdiction", "venue", "laws of", "dispute resolution")),
    ClauseDefinition("Payment Terms", ("payment terms", "fees", "invoice", "net 30", "late payment", "pricing")),
)


class ClauseDetector:
    def detect(self, text: str) -> list[dict]:
        sections = split_into_sections(text)
        detected: list[dict] = []

        for clause in CLAUSE_DEFINITIONS:
            best_match = self._best_section_match(clause, sections)
            if best_match:
                detected.append(best_match)

        return detected

    def classify(self, text: str) -> dict:
        sections = split_into_sections(text)
        scored_matches: list[dict] = []

        for clause in CLAUSE_DEFINITIONS:
            best_match = self._best_section_match(clause, sections)
            if best_match:
                scored_matches.append(best_match)

        if not scored_matches:
            return {
                "name": "None",
                "confidence": 0.0,
                "matched_keywords": [],
                "span_preview": "",
            }

        best = max(scored_matches, key=lambda item: item["confidence"])
        return {
            "name": best["name"],
            "confidence": best["confidence"],
            "matched_keywords": best["matched_keywords"],
            "span_preview": best["span_preview"],
        }

    def _best_section_match(self, clause: ClauseDefinition, sections: list[str]) -> dict | None:
        best_score = 0
        best_section = ""
        matched_keywords: list[str] = []

        for section in sections:
            lowered = section.lower()
            current_keywords = [keyword for keyword in clause.keywords if keyword in lowered]
            score = len(current_keywords)
            if score > best_score:
                best_score = score
                best_section = section
                matched_keywords = current_keywords

        if not best_section:
            return None

        confidence = min(0.35 + 0.15 * best_score, 0.98)
        preview = normalize_whitespace(best_section[:320])
        return {
            "name": clause.name,
            "extracted_text": best_section,
            "confidence": round(confidence, 2),
            "matched_keywords": matched_keywords,
            "span_preview": preview,
        }
