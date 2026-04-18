import re


class EntityExtractor:
    def extract(self, text: str) -> dict:
        parties = self._unique_matches(
            re.findall(r"\b([A-Z][A-Za-z&,\.\s]{2,40}(?:Inc|LLC|Ltd|Corporation|Company|Corp))\b", text)
        )
        dates = self._unique_matches(
            re.findall(
                r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+\d{4})\b",
                text,
            )
        )
        amounts = self._unique_matches(re.findall(r"\$\s?\d[\d,]*(?:\.\d{2})?", text))

        return {
            "parties": parties[:10],
            "dates": dates[:10],
            "amounts": amounts[:10],
        }

    def _unique_matches(self, matches: list[str]) -> list[str]:
        seen: set[str] = set()
        unique: list[str] = []
        for match in matches:
            item = " ".join(match.split())
            if item and item not in seen:
                seen.add(item)
                unique.append(item)
        return unique

