function ReportView({ report }) {
    if (!report) {
        return null
    }

    const metadata = report.extracted_metadata || []
    const findings = report.findings || []

    return (
        <section className="report-panel">
            <div className={`risk risk-${report.metadata_risk_level?.toLowerCase()}`}>
                <span>{report.metadata_risk_level} Risk</span>
                <strong>{report.metadata_risk_score}/100</strong>
            </div>

            <p className="summary">{report.summary}</p>

            <h2>Document</h2>
            <div className="metadata-table">
                <div>
                    <span>Document Name</span>
                    <strong>{report.document_name}</strong>
                </div>
                <div>
                    <span>File Type</span>
                    <strong>{report.file_type}</strong>
                </div>
            </div>

            <h2>Extracted Metadata</h2>
            <div className="metadata-table">
                {Object.entries(metadata).map(([key, value]) => (
                    <div key={key}>
                        <span>{key}</span>
                        <strong>{value ? String(value) : 'Not available'}</strong>
                    </div>
                ))}
            </div>

            <h2>Findings</h2>

            {findings.length === 0 ? (
                <p>No findings detected.</p>
            ) : (
                <div className="findings-list">
                    {findings.map((finding, index) => (
                        <article className="finding-card" key={`${finding.title}-${index}`}>
                            <div className="finding-header">
                                <h3>{finding.title}</h3>
                                <span>{finding.severity}</span>
                            </div>

                            <p>{finding.explanation}</p>

                            <small>
                                Confidence: {Math.round(finding.confidence * 100)}%
                            </small>
                        </article>
                    ))}
                </div>
            )}
        </section>
    )
}

export default ReportView