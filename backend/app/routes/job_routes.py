from fastapi import APIRouter, HTTPException
from app.services.job_classifier import JobClassifier
from app.services.skill_extractor import SkillExtractor
from app.services.similarity_matcher import SimilarityMatcher
from app.models.schemas import JobAnalysisResult, JobMatchResult
from app.models.database import get_resumes_collection

router = APIRouter()

# Initialize services
job_classifier = JobClassifier()
skill_extractor = SkillExtractor()
matcher = SimilarityMatcher()

@router.post("/job/analyze", response_model=JobAnalysisResult)
async def analyze_job(data: dict):
    """Analyze job description and extract requirements"""
    job_description = data.get("job_description")
    
    if not job_description:
        raise HTTPException(status_code=400, detail="job_description is required")
    
    # Classify job
    job_level = job_classifier.classify_job_level(job_description)
    job_domain = job_classifier.classify_job_domain(job_description)
    
    # Extract requirements
    key_requirements = job_classifier.extract_requirements(job_description)
    
    # Extract required skills
    required_skills = skill_extractor.extract_skills(job_description)
    
    return JobAnalysisResult(
        job_level=job_level,
        job_domain=job_domain,
        key_requirements=key_requirements,
        required_skills=required_skills
    )

@router.post("/job/match", response_model=JobMatchResult)
async def match_resume_to_job(data: dict):
    """Match resume against job description"""
    resume_id = data.get("resume_id")
    job_description = data.get("job_description")
    
    if not resume_id or not job_description:
        raise HTTPException(
            status_code=400,
            detail="resume_id and job_description are required"
        )
    
    # Get resume
    collection = get_resumes_collection()
    resume = await collection.find_one({"_id": resume_id})
    
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    resume_text = resume["text"]
    
    # Extract skills
    resume_skills = skill_extractor.extract_skills(resume_text)
    job_skills = skill_extractor.extract_skills(job_description)
    
    # Match skills
    skill_match = matcher.match_skills(resume_skills, job_skills)
    
    # Calculate match score
    match_score = matcher.calculate_match_score(
        resume_text,
        job_description,
        resume_skills,
        job_skills
    )
    
    # Classify job
    job_level = job_classifier.classify_job_level(job_description)
    job_domain = job_classifier.classify_job_domain(job_description)
    key_requirements = job_classifier.extract_requirements(job_description)
    
    return JobMatchResult(
        match_score=match_score,
        matching_skills=skill_match["matching"],
        missing_skills=skill_match["missing"],
        job_level=job_level,
        job_domain=job_domain,
        key_requirements=key_requirements
    )
