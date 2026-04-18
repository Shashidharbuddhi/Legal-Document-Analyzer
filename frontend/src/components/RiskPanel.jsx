export default function RiskPanel({ risk }) {
  return (
    <section className="card">
      <div className="section-header">
        <div>
          <p className="section-kicker">Risk</p>
          <h2>Exposure overview</h2>
        </div>
        <span className={`risk-badge ${risk?.overall_risk?.toLowerCase() || "low"}`}>
          {risk?.overall_risk || "Low"}
        </span>
      </div>
      {risk ? (
        <>
          <div className="summary-block">
            <h3>Obligations</h3>
            <ul>
              {risk.obligations.length ? risk.obligations.map((item) => <li key={item}>{item}</li>) : <li>No obligations detected.</li>}
            </ul>
          </div>
          <div className="summary-block">
            <h3>Flags</h3>
            <div className="risk-flags">
              {risk.flags.length ? (
                risk.flags.map((flag) => (
                  <article key={`${flag.title}-${flag.matched_text}`} className="risk-flag">
                    <div className="flag-header">
                      <strong>{flag.title}</strong>
                      <span className={`risk-badge ${flag.level.toLowerCase()}`}>{flag.level}</span>
                    </div>
                    <p>{flag.description}</p>
                    <small>{flag.matched_text}</small>
                  </article>
                ))
              ) : (
                <p className="muted">No explicit high-risk patterns were found.</p>
              )}
            </div>
          </div>
        </>
      ) : (
        <p className="muted">Risk indicators will appear after analysis.</p>
      )}
    </section>
  );
}

