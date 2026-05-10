from fastapi import FastAPI, UploadFile, File
import fitz
from analyzer.extractor import extract_cleaned_value

app = FastAPI()


@app.post("/extract-metadata")
async def extract_metadata(file: UploadFile = File(...)):
    try:
        file_byte_data = await file.read()
        with fitz.open(stream=file_byte_data, filetype="pdf") as pdf_document:
            file_size = len(file_byte_data)
            file_name = file.filename
            meta_data = extract_cleaned_value(pdf_document.metadata)
            return {
                "file_name": file_name,
                "file_size": file_size,
                "meta_data": meta_data,
            }
    except Exception as e:
        return {
            "file_name": file.filename,
            "content": "Could not parse the file, try again with pdf documents.",
        }
