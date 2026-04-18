from __future__ import annotations

from app.services.text_utils import normalize_whitespace, split_into_sentences


RISK_PATTERNS = (
    ("Unlimited liability", ("unlimited liability", "without limitation"), "High"),
    ("One-sided termination", ("sole discretion", "terminate at any time", "without cause"), "High"),
    ("Strict penalties", ("penalty", "liquidated damages", "immediate suspension"), "Medium"),
    ("Broad indemnity", ("indemnify and hold harmless", "all claims", "any and all losses"), "Medium"),
    ("Aggressive payment terms", ("late fee", "interest at", "accelerated payment"), "Medium"),
)


class RiskAnalyzer:
    def analyze(self, text: str, clauses: list[dict]) -> dict:
        sentences = split_into_sentences(text)
        flags: list[dict] = []

        for title, phrases, level in RISK_PATTERNS:
            for sentence in sentences:
                lowered = sentence.lower()
                matches = [phrase for phrase in phrases if phrase in lowered]
                if matches:
                    flags.append(
                        {
                            "title": title,
                            "description": f"Matched legal risk cues: {', '.join(matches)}.",
                            "level": level,
                            "matched_text": normalize_whitespace(sentence),
                        }
                    )
                    break

        obligations = self._extract_obligations(sentences)
        overall_risk = self._overall_risk(flags, clauses)

        return {
            "overall_risk": overall_risk,
            "obligations": obligations,
            "flags": flags,
        }

    def _extract_obligations(self, sentences: list[str]) -> list[str]:
        obligations = [
            normalize_whitespace(sentence)
            for sentence in sentences
            if any(marker in sentence.lower() for marker in ("shall", "must", "required to", "agrees to"))
        ]
        return obligations[:6]

    def _overall_risk(self, flags: list[dict], clauses: list[dict]) -> str:
        if any(flag["level"] == "High" for flag in flags):
            return "High"
        if flags or any(clause["name"] in {"Liability", "Indemnity", "Termination"} for clause in clauses):
            return "Medium"
        return "Low"

