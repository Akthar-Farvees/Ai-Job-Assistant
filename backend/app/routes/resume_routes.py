from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.resume_parser import ResumeParser
from app.services.skill_extractor import SkillExtractor
from app.models.schemas import ResumeUploadResponse, ResumeAnalysisResult, ResumeSection
from app.models.database import get_resumes_collection
import os
import uuid
from datetime import datetime

router = APIRouter()

# Initialize services
resume_parser = ResumeParser()
skill_extractor = SkillExtractor()

@router.post("/resume/upload", response_model=ResumeUploadResponse)
async def upload_resume(file: UploadFile = File(...)):
    """Upload and parse a resume file"""
    
    # Validate file extension
    file_extension = os.path.splitext(file.filename)[1]
    if file_extension.lower() not in ['.pdf', '.docx', '.doc']:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported")
    
    # Generate unique ID
    resume_id = str(uuid.uuid4())
    
    # Save file
    file_path = f"uploads/{resume_id}{file_extension}"
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    
    try:
        # Extract text
        text = resume_parser.extract_text(file_path, file_extension)
        
        if not text:
            raise HTTPException(status_code=400, detail="Could not extract text from file")
        
        # Store in database
        collection = get_resumes_collection()
        await collection.insert_one({
            "_id": resume_id,
            "filename": file.filename,
            "text": text,
            "file_path": file_path,
            "uploaded_at": datetime.utcnow(),
        })
        
        return ResumeUploadResponse(resume_id=resume_id, text=text)
        
    except Exception as e:
        # Clean up file on error
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/resume/analyze", response_model=ResumeAnalysisResult)
async def analyze_resume(data: dict):
    """Analyze resume structure and extract skills"""
    resume_id = data.get("resume_id")
    
    if not resume_id:
        raise HTTPException(status_code=400, detail="resume_id is required")
    
    # Get resume from database
    collection = get_resumes_collection()
    resume = await collection.find_one({"_id": resume_id})
    
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    text = resume["text"]
    
    # Detect sections
    sections_dict = resume_parser.detect_sections(text)
    
    # Extract skills
    skills = skill_extractor.extract_skills(text)
    
    # Find missing sections
    all_sections = ["Summary", "Education", "Experience", "Skills", "Projects", "Certifications"]
    missing = [s for s in all_sections if not sections_dict.get(s, False)]
    
    # Calculate ATS score
    ats_score = resume_parser.calculate_ats_score(sections_dict, skills)
    
    # Format sections for response
    sections = [
        ResumeSection(name=name, found=found)
        for name, found in sections_dict.items()
    ]
    
    return ResumeAnalysisResult(
        id=resume_id,
        sections=sections,
        skills=skills,
        missing_sections=missing,
        ats_score=ats_score
    )

@router.get("/resume/{resume_id}")
async def get_resume(resume_id: str):
    """Get resume details"""
    collection = get_resumes_collection()
    resume = await collection.find_one({"_id": resume_id})
    
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    return {
        "id": resume["_id"],
        "filename": resume["filename"],
        "uploaded_at": resume["uploaded_at"],
        "text": resume["text"][:500]  # Return preview
    }
