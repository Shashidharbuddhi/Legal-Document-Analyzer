from app.services.clause_detector import ClauseDetector
from app.services.entities import EntityExtractor
from app.services.parser import DocumentParser
from app.services.risk_analyzer import RiskAnalyzer
from app.services.summarizer import Summarizer


class DocumentAnalyzer:
    def __init__(self) -> None:
        self.parser = DocumentParser()
        self.clause_detector = ClauseDetector()
        self.summarizer = Summarizer()
        self.risk_analyzer = RiskAnalyzer()
        self.entity_extractor = EntityExtractor()

    def run(self, text: str, filename: str) -> dict:
        clauses = self.clause_detector.detect(text)
        summary = self.summarizer.generate(text, clauses, filename)
        risk = self.risk_analyzer.analyze(text, clauses)
        entities = self.entity_extractor.extract(text)

        return {
            "clauses": clauses,
            "summary": summary,
            "risk": risk,
            "entities": entities,
        }

