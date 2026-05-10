function FileUpload({ selectedFile, loading, error, onFileChange, onAnalyze }) {
    return (
        <section className="upload-panel">
            <h2>Upload PDF</h2>

            <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={onFileChange}
            />

            {selectedFile && (
                <div className="file-info">
                    <strong>{selectedFile.name}</strong>
                    <span>{(selectedFile.size / 1024 / 1024).toFixed(2)} MB</span>
                </div>
            )}

            {error && <p className="error">{error}</p>}

            <button type="button" onClick={onAnalyze} disabled={loading}>
                {loading ? 'Analyzing...' : 'Analyze Document'}
            </button>
        </section>
    )
}

export default FileUpload