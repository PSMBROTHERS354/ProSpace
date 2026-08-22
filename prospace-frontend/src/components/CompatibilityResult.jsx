function CompatibilityResult({ result }) {
  if (!result) return null;

  const toneClass = `result-panel result-${result.result}`;

  return (
    <section className={toneClass}>
      <div className="result-header-row">
        <div>
          <p className="eyebrow">Compatibility verdict</p>
          <h3>{result.result.replaceAll('_', ' ')}</h3>
        </div>
        <span className="pill">Confidence: {result.confidence}</span>
      </div>
      <p>{result.summary}</p>
      <div className="result-grid">
        {Object.entries(result.details || {}).map(([key, value]) => (
          <div key={key} className="result-item">
            <span className="result-item-label">{key}</span>
            <span className="result-item-value">{String(value).replaceAll('_', ' ')}</span>
          </div>
        ))}
      </div>
    </section>
  );
}

export default CompatibilityResult;
