from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.models.document import Document
from app.schemas.document import (
    AnalysisResponse,
    ClauseListResponse,
    DocumentDetailResponse,
    DocumentListItem,
    SummaryResponse,
    UploadResponse,
)
from app.services.analyzer import DocumentAnalyzer
from app.services.storage import persist_document_file

router = APIRouter(tags=["documents"])
analyzer = DocumentAnalyzer()


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> UploadResponse:
    stored_file = persist_document_file(file)
    parsed_text = analyzer.parser.extract_text(Path(stored_file["path"]), file.filename or "document")

    document = Document(
        filename=file.filename or stored_file["saved_name"],
        content_type=file.content_type or "application/octet-stream",
        file_path=stored_file["path"],
        raw_text=parsed_text,
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    return UploadResponse(
        document_id=document.id,
        filename=document.filename,
        content_type=document.content_type,
        text_preview=parsed_text[:500],
    )


@router.post("/analyze/{document_id}", response_model=AnalysisResponse)
def analyze_document(document_id: int, db: Session = Depends(get_db)) -> AnalysisResponse:
    document = db.get(Document, document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    if not document.raw_text.strip():
        raise HTTPException(status_code=400, detail="Document contains no analyzable text")

    result = analyzer.run(document.raw_text, document.filename)

    document.short_summary = result["summary"]["short_summary"]
    document.detailed_summary = result["summary"]["detailed_summary"]
    document.risk_level = result["risk"]["overall_risk"]
    document.analysis_payload = result
    db.add(document)
    db.commit()

    return AnalysisResponse(document_id=document.id, filename=document.filename, **result)


@router.get("/summary/{document_id}", response_model=SummaryResponse)
def get_summary(document_id: int, db: Session = Depends(get_db)) -> SummaryResponse:
    document = db.get(Document, document_id)
    if not document or not document.analysis_payload:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return SummaryResponse(
        document_id=document.id,
        filename=document.filename,
        summary=document.analysis_payload["summary"],
    )


@router.get("/clauses/{document_id}", response_model=ClauseListResponse)
def get_clauses(document_id: int, db: Session = Depends(get_db)) -> ClauseListResponse:
    document = db.get(Document, document_id)
    if not document or not document.analysis_payload:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return ClauseListResponse(
        document_id=document.id,
        filename=document.filename,
        clauses=document.analysis_payload["clauses"],
    )


@router.get("/documents", response_model=list[DocumentListItem])
def list_documents(db: Session = Depends(get_db)) -> list[DocumentListItem]:
    documents = db.query(Document).order_by(Document.created_at.desc()).all()
    return [
        DocumentListItem(
            id=doc.id,
            filename=doc.filename,
            content_type=doc.content_type,
            created_at=doc.created_at,
            risk_level=doc.risk_level,
            has_analysis=bool(doc.analysis_payload),
        )
        for doc in documents
    ]


@router.get("/documents/{document_id}", response_model=DocumentDetailResponse)
def get_document_detail(document_id: int, db: Session = Depends(get_db)) -> DocumentDetailResponse:
    document = db.get(Document, document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    return DocumentDetailResponse(
        id=document.id,
        filename=document.filename,
        content_type=document.content_type,
        created_at=document.created_at,
        raw_text=document.raw_text,
        analysis=document.analysis_payload,
    )

