from fastapi import FastAPI, UploadFile, File, HTTPException
import fitz
from analyzer.extractor import extract_cleaned_value
from analyzer.checks import run_all_checks
from analyzer.scorer import score_findings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["POST"],
    allow_headers=["*"],
)


@app.post("/analyze")
async def extract_metadata(file: UploadFile = File(...)):
    try:
        file_byte_data = await file.read()
        with fitz.open(stream=file_byte_data, filetype="pdf") as pdf_document:
            file_name = file.filename
            meta_data = extract_cleaned_value(pdf_document.metadata)
            findings = run_all_checks(meta_data, file_name)
            score = score_findings(findings)

            return {
                "document_name": file_name,
                "file_type": file.content_type,
                "metadata_risk_score": score["score"],
                "metadata_risk_level": score["risk_level"],
                "summary": score["summary"],
                "extracted_metadata": meta_data,
                "findings": findings,
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
