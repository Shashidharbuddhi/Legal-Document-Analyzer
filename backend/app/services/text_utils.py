import re


def split_into_sections(text: str) -> list[str]:
    blocks = [block.strip() for block in re.split(r"\n{2,}", text) if block.strip()]
    if blocks:
        return blocks
    return [chunk.strip() for chunk in re.split(r"(?<=[.;])\s+", text) if chunk.strip()]


def split_into_sentences(text: str) -> list[str]:
    return [sentence.strip() for sentence in re.split(r"(?<=[.!?])\s+", text) if sentence.strip()]


def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()

