from datetime import datetime
from typing import Any

from pydantic import BaseModel


class UploadResponse(BaseModel):
    document_id: int
    filename: str
    content_type: str
    text_preview: str


class ClauseItem(BaseModel):
    name: str
    extracted_text: str
    confidence: float
    matched_keywords: list[str]
    span_preview: str


class SummaryPayload(BaseModel):
    short_summary: str
    detailed_summary: str
    key_points: list[str]


class RiskFlag(BaseModel):
    title: str
    description: str
    level: str
    matched_text: str


class RiskPayload(BaseModel):
    overall_risk: str
    obligations: list[str]
    flags: list[RiskFlag]


class EntityPayload(BaseModel):
    parties: list[str]
    dates: list[str]
    amounts: list[str]


class AnalysisResponse(BaseModel):
    document_id: int
    filename: str
    clauses: list[ClauseItem]
    summary: SummaryPayload
    risk: RiskPayload
    entities: EntityPayload


class SummaryResponse(BaseModel):
    document_id: int
    filename: str
    summary: SummaryPayload


class ClauseListResponse(BaseModel):
    document_id: int
    filename: str
    clauses: list[ClauseItem]


class DocumentListItem(BaseModel):
    id: int
    filename: str
    content_type: str
    created_at: datetime
    risk_level: str | None
    has_analysis: bool


class DocumentDetailResponse(BaseModel):
    id: int
    filename: str
    content_type: str
    created_at: datetime
    raw_text: str
    analysis: dict[str, Any] | None

