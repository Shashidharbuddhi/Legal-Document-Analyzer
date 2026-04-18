function EntityGroup({ title, items }) {
  return (
    <div className="summary-block">
      <h3>{title}</h3>
      <div className="chip-row">
        {items?.length ? items.map((item) => <span key={item} className="chip">{item}</span>) : <p className="muted">No entities found.</p>}
      </div>
    </div>
  );
}

export default function EntityPanel({ entities, rawText }) {
  return (
    <section className="card entity-panel">
      <div className="section-header">
        <div>
          <p className="section-kicker">Entities</p>
          <h2>Parties, dates, and amounts</h2>
        </div>
      </div>
      {entities ? (
        <>
          <EntityGroup title="Parties" items={entities.parties} />
          <EntityGroup title="Dates" items={entities.dates} />
          <EntityGroup title="Amounts" items={entities.amounts} />
        </>
      ) : (
        <p className="muted">Entity extraction will appear after analysis.</p>
      )}
      <div className="summary-block">
        <h3>Preview</h3>
        <p className="document-preview">{rawText || "Uploaded document text will appear here."}</p>
      </div>
    </section>
  );
}

