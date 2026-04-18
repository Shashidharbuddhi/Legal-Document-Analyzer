export default function SummaryPanel({ summary, filename }) {
  return (
    <section className="card">
      <div className="section-header">
        <div>
          <p className="section-kicker">Summary</p>
          <h2>{filename}</h2>
        </div>
      </div>
      {summary ? (
        <>
          <div className="summary-block">
            <h3>TL;DR</h3>
            <p>{summary.short_summary}</p>
          </div>
          <div className="summary-block">
            <h3>Structured summary</h3>
            <p>{summary.detailed_summary}</p>
          </div>
          <div className="summary-block">
            <h3>Key points</h3>
            <ul>
              {summary.key_points.map((point) => (
                <li key={point}>{point}</li>
              ))}
            </ul>
          </div>
        </>
      ) : (
        <p className="muted">Summary will appear after analysis.</p>
      )}
    </section>
  );
}

