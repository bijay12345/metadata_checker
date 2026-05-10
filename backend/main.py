from fastapi import FastAPI, UploadFile, File
import fitz
from analyzer.extractor import extract_cleaned_value
from analyzer.checks import run_all_checks

app = FastAPI()


@app.post("/extract-metadata")
async def extract_metadata(file: UploadFile = File(...)):
    try:
        file_byte_data = await file.read()
        with fitz.open(stream=file_byte_data, filetype="pdf") as pdf_document:
            file_size = len(file_byte_data)
            file_name = file.filename
            meta_data = extract_cleaned_value(pdf_document.metadata)
            findings = run_all_checks(meta_data, file_name)
            return {
                "file_name": file_name,
                "file_size": file_size,
                "meta_data": meta_data,
                "findings": findings,
            }
    except Exception as e:
        return {
            "file_name": file.filename,
            "content": "Could not parse the file, try again with pdf documents.",
        }
