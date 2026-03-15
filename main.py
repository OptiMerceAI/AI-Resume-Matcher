from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from ai_service import analyze_resume
from resume_parser import extract_text
import json

app = FastAPI()

@app.post("/analyze")
async def analyze_resume_endpoint(
    file: UploadFile = File(...),
    job_description: str = Form(default="")  # Use Form for string inputs in POST
):
    try:
        # Extract text from uploaded resume file
        resume_text = extract_text(file.file)

        # Get AI response as string
        ai_text = analyze_resume(resume_text, job_description)

        # Try parsing AI response as JSON
        try:
            ai_json = json.loads(ai_text)
        except json.JSONDecodeError:
            # Fallback: wrap raw AI text
            ai_json = {"raw": ai_text}

        return JSONResponse(content=ai_json)

    except Exception as e:
        # Catch unexpected errors
        raise HTTPException(status_code=500, detail=str(e))