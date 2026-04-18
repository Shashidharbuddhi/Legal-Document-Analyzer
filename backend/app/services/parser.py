from pathlib import Path


class DocumentParser:
    def extract_text(self, path: Path, original_name: str) -> str:
        suffix = path.suffix.lower() or Path(original_name).suffix.lower()

        if suffix == ".pdf":
            return self._extract_pdf_text(path)
        if suffix == ".docx":
            return self._extract_docx_text(path)
        if suffix == ".txt":
            return self._extract_txt_text(path)

        raise ValueError(f"Unsupported file type: {suffix}")

    def _extract_pdf_text(self, path: Path) -> str:
        try:
            import fitz
        except ImportError:
            fitz = None

        try:
            import pdfplumber
        except ImportError:
            pdfplumber = None

        if fitz is None and pdfplumber is None:
            raise ImportError("PDF parsing requires PyMuPDF or pdfplumber to be installed")

        texts: list[str] = []

        try:
            with fitz.open(path) as pdf:
                for page in pdf:
                    texts.append(page.get_text("text"))
        except Exception:
            texts = []

        if not any(texts) and pdfplumber is not None:
            with pdfplumber.open(path) as pdf:
                texts = [(page.extract_text() or "") for page in pdf.pages]

        return self._normalize_text("\n".join(texts))

    def _extract_docx_text(self, path: Path) -> str:
        try:
            import docx
        except ImportError as exc:
            raise ImportError("DOCX parsing requires python-docx to be installed") from exc

        document = docx.Document(path)
        lines = [paragraph.text for paragraph in document.paragraphs if paragraph.text.strip()]
        return self._normalize_text("\n".join(lines))

    def _extract_txt_text(self, path: Path) -> str:
        return self._normalize_text(path.read_text(encoding="utf-8", errors="ignore"))

    def _normalize_text(self, text: str) -> str:
        lines = [line.strip() for line in text.splitlines()]
        cleaned = [line for line in lines if line]
        return "\n".join(cleaned)
