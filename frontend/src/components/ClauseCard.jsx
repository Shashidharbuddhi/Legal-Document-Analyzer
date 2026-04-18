export default function ClauseCard({ clause }) {
  return (
    <article className="clause-card">
      <div className="flag-header">
        <h3>{clause.name}</h3>
        <span className="pill">{Math.round(clause.confidence * 100)}%</span>
      </div>
      <p>{clause.span_preview}</p>
      <small>Keywords: {clause.matched_keywords.join(", ") || "semantic match"}</small>
    </article>
  );
}

