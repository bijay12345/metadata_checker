

const BACKEND_ANALYZE_API = 'http://localhost:8000/analyze'

export async function analyzeDocument(file) {

    const formData = new FormData();
    formData.append('file', file)

    const response = await fetch(BACKEND_ANALYZE_API, {
        method: 'POST',
        body: formData,
    });

    if (!response.ok) {
        const errorData = await response.json().catch(() => null)
        throw new Error(errorData?.detail || 'Failed to analyze document');
    }

    return response.json();

}