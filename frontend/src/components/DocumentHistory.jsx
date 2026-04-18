export default function DocumentHistory({ documents, activeId, onSelect }) {
  return (
    <section className="history-panel">
      <div className="section-header">
        <div>
          <p className="section-kicker">Library</p>
          <h2>Previous analyses</h2>
        </div>
      </div>
      <div className="history-list">
        {documents.map((document) => (
          <button
            key={document.id}
            className={`history-item ${activeId === document.id ? "active" : ""}`}
            onClick={() => onSelect(document.id)}
          >
            <span>{document.filename}</span>
            <small>{document.risk_level || "Not analyzed"}</small>
          </button>
        ))}
        {!documents.length && <p className="muted">Uploaded documents will appear here.</p>}
      </div>
    </section>
  );
}

