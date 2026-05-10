from fastapi import FastAPI, UploadFile, File
import fitz

app = FastAPI()


@app.post("/extract-metadata")
async def extract_metadata(file: UploadFile = File(...)):
    try:
        file_byte_data = await file.read()
        contents = []
        with fitz.open(stream=file_byte_data, filetype="pdf") as pdf_document:
            for page in pdf_document:
                contents.append(page.get_text())

        content_data = "".join(contents)

        return {"file_name": file.filename, "content": content_data}
    except Exception as e:
        return {
            "file_name": file.filename,
            "content": "Could not parse the file, try again with pdf documents.",
        }
