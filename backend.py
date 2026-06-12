from fastapi import FastAPI, UploadFile, File
from pypdf import PdfReader
import io

from database import init_db, save_application, search_in_db
from ai_service import extract_data_from_text

app = FastAPI()

init_db()

@app.post("/analyze-cv")
async def analyze_cv(file: UploadFile = File(...)):

    file_bytes = await file.read()
    pdf_reader = PdfReader(io.BytesIO(file_bytes))
    
    kinyert_szoveg = ""
    for page in pdf_reader.pages:
        kinyert_szoveg += page.extract_text() or ""
        
    ai_adat = extract_data_from_text(kinyert_szoveg)
    
    applicant_name = ai_adat.get("name", "Ismeretlen Jelentkező")
    applicant_email = ai_adat.get("email", "")
    
    save_application(applicant_name, applicant_email, ai_adat)
    
    return {"message": "Jelentkezés sikeresen mentve!", "data": ai_adat}

@app.get("/search")
def search_applicants(name: str):

    results = search_in_db(name)
    return {"results": results}