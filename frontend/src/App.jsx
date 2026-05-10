import { useState } from 'react'
import './App.css'
import FileUpload from './components/FileUpload'
import ReportView from './components/ReportView'
import { analyzeDocument } from './api/analyze'

function App() {
  const [selectedFile, setSelectedFile] = useState(null)
  const [report, setReport] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  function handleFileChange(event) {
    const file = event.target.files[0]

    setError('')
    setReport(null)

    if (!file) {
      setSelectedFile(null)
      return
    }

    if (file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
      setSelectedFile(null)
      setError('Only PDF files are supported.')
      return
    }

    if (file.size > 10 * 1024 * 1024) {
      setSelectedFile(null)
      setError('File size must be 10MB or smaller.')
      return
    }

    setSelectedFile(file)
  }

  async function handleAnalyze() {
    if (!selectedFile) {
      setError('Please select a PDF file first.')
      return
    }

    try {
      setLoading(true)
      setError('')
      setReport(null)

      const result = await analyzeDocument(selectedFile)
      setReport(result)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="app-shell">
      <header className="app-header">
        <h1>Document Metadata Checker</h1>
        <p>Upload a PDF to inspect metadata signals and risk indicators.</p>
      </header>

      <FileUpload
        selectedFile={selectedFile}
        loading={loading}
        error={error}
        onFileChange={handleFileChange}
        onAnalyze={handleAnalyze}
      />

      <ReportView report={report} />
    </main>
  )
}

export default App