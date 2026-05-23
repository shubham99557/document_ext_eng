from fastapi import FastAPI, UploadFile, File
import shutil
import json
import os

from extractor import extract_text_from_pdf
from gemini_service import extract_resume_data
from fallback_extractor import fallback_extract
from utils import clean_json_response
from schemas import ResumeSchema

from database import SessionLocal, engine
from models import ResumeData, Base


# CREATE DATABASE TABLES
Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Document Extraction Engine Running"}


@app.post("/extract-resume")
async def extract_resume(file: UploadFile = File(...)):

    try:
        # CREATE uploads FOLDER IF NOT EXISTS
        os.makedirs("../uploads", exist_ok=True)

        # SAVE UPLOADED FILE
        upload_path = f"../uploads/{file.filename}"

        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # EXTRACT TEXT FROM PDF
        extracted_text = extract_text_from_pdf(upload_path)

        # GEMINI AI EXTRACTION
        ai_response = extract_resume_data(extracted_text)

        # HANDLE GEMINI FAILURE
        if ai_response is None:

            cleaned_response = fallback_extract(extracted_text)

        else:

            cleaned_response = clean_json_response(ai_response)


        # VALIDATE RESPONSE
        validated_response = ResumeSchema(**cleaned_response)

        # DATABASE STORAGE
        db = SessionLocal()

        resume_entry = ResumeData(
            name=validated_response.name,
            email=validated_response.email,
            phone=validated_response.phone,
            skills=json.dumps(validated_response.skills),
            education=validated_response.education,
            projects=json.dumps(validated_response.projects)
        )

        db.add(resume_entry)
        db.commit()
        db.refresh(resume_entry)
        db.close()

        return {
            "success": True,
            "message": "Resume extracted and stored successfully",
            "data": validated_response.dict()
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    
@app.get("/all-resumes")
def get_all_resumes():

    db = SessionLocal()

    resumes = db.query(ResumeData).all()

    db.close()

    return resumes