import { useEffect, useState, startTransition } from "react";

import { analyzeDocument, fetchDocumentDetail, listDocuments, uploadDocument } from "./lib/api";
import ClauseCard from "./components/ClauseCard";
import DocumentHistory from "./components/DocumentHistory";
import EntityPanel from "./components/EntityPanel";
import RiskPanel from "./components/RiskPanel";
import SummaryPanel from "./components/SummaryPanel";
import UploadPanel from "./components/UploadPanel";

const initialStatus = "Upload a legal document to extract clauses, summaries, and risk signals.";

export default function App() {
  const [documents, setDocuments] = useState([]);
  const [activeDocument, setActiveDocument] = useState(null);
  const [status, setStatus] = useState(initialStatus);
  const [isBusy, setIsBusy] = useState(false);

  useEffect(() => {
    refreshDocuments();
  }, []);

  async function refreshDocuments() {
    const items = await listDocuments();
    startTransition(() => setDocuments(items));
    if (items.length && !activeDocument) {
      loadDocument(items[0].id);
    }
  }

  async function handleUpload(file) {
    setIsBusy(true);
    setStatus(`Uploading ${file.name}...`);
    try {
      const uploaded = await uploadDocument(file);
      setStatus(`Uploaded ${uploaded.filename}. Running analysis...`);
      const analysis = await analyzeDocument(uploaded.document_id);
      startTransition(() => {
        setActiveDocument({
          id: analysis.document_id,
          filename: analysis.filename,
          raw_text: uploaded.text_preview,
          analysis,
        });
      });
      await refreshDocuments();
      setStatus(`Analysis complete for ${analysis.filename}.`);
    } catch (error) {
      setStatus(error.message || "Upload failed.");
    } finally {
      setIsBusy(false);
    }
  }

  async function loadDocument(documentId) {
    setIsBusy(true);
    setStatus("Loading saved analysis...");
    try {
      const detail = await fetchDocumentDetail(documentId);
      setActiveDocument(detail);
      setStatus(`Showing ${detail.filename}.`);
    } catch (error) {
      setStatus(error.message || "Unable to load document.");
    } finally {
      setIsBusy(false);
    }
  }

  const analysis = activeDocument?.analysis || activeDocument;
  const clauses = analysis?.clauses || [];
  const summary = analysis?.summary;
  const risk = analysis?.risk;
  const entities = analysis?.entities;

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div>
          <p className="eyebrow">AI Contract Intelligence</p>
          <h1>Legal Document Analyzer</h1>
          <p className="lede">
            Upload agreements, surface clauses, and turn dense legal text into a review-ready briefing.
          </p>
        </div>
        <DocumentHistory documents={documents} activeId={activeDocument?.id} onSelect={loadDocument} />
      </aside>

      <main className="main-content">
        <UploadPanel onUpload={handleUpload} isBusy={isBusy} status={status} />

        {activeDocument && (
          <section className="dashboard-grid">
            <SummaryPanel summary={summary} filename={activeDocument.filename} />
            <RiskPanel risk={risk} />
            <section className="card clauses-panel">
              <div className="section-header">
                <div>
                  <p className="section-kicker">Clauses</p>
                  <h2>Detected key terms</h2>
                </div>
                <span className="pill">{clauses.length} found</span>
              </div>
              <div className="clause-list">
                {clauses.map((clause) => (
                  <ClauseCard key={clause.name} clause={clause} />
                ))}
                {!clauses.length && <p className="muted">No target clauses were detected yet.</p>}
              </div>
            </section>
            <EntityPanel entities={entities} rawText={activeDocument.raw_text} />
          </section>
        )}
      </main>
    </div>
  );
}

