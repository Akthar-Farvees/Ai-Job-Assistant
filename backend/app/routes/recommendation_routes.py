from fastapi import APIRouter, HTTPException
from app.services.recommendation_engine import RecommendationEngine
from app.services.skill_extractor import SkillExtractor
from app.services.resume_parser import ResumeParser
from app.models.schemas import SkillRecommendation, InterviewQuestion, ResumeImprovement
from app.models.database import get_resumes_collection
from typing import List

router = APIRouter()

# Initialize services
recommendation_engine = RecommendationEngine()
skill_extractor = SkillExtractor()
resume_parser = ResumeParser()

@router.post("/recommendations/skills", response_model=List[SkillRecommendation])
async def get_skill_recommendations(data: dict):
    """Get personalized skill recommendations"""
    resume_id = data.get("resume_id")
    target_job = data.get("target_job")
    
    if not resume_id:
        raise HTTPException(status_code=400, detail="resume_id is required")
    
    # Get resume
    collection = get_resumes_collection()
    resume = await collection.find_one({"_id": resume_id})
    
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Extract current skills
    current_skills = skill_extractor.extract_skills(resume["text"])
    
    # If target job provided, extract those skills
    if target_job:
        target_skills = skill_extractor.extract_skills(target_job)
    else:
        # Use common in-demand skills
        target_skills = [
            "Python", "JavaScript", "React", "AWS", "Docker",
            "SQL", "Git", "API", "Machine Learning", "Communication"
        ]
    
    recommendations = recommendation_engine.generate_skill_recommendations(
        current_skills,
        target_skills
    )
    
    return recommendations

@router.post("/recommendations/interview", response_model=List[InterviewQuestion])
async def get_interview_questions(data: dict):
    """Generate practice interview questions"""
    job_role = data.get("job_role", "Software Engineer")
    skills = data.get("skills", [])
    
    questions = recommendation_engine.generate_interview_questions(job_role, skills)
    
    return questions


@router.post("/recommendations/interview/practice")
async def practice_interview_answer(data: dict):
    """Evaluate a user's answer to an interview question and provide feedback."""
    question = data.get("question")
    answer = data.get("answer")
    skills = data.get("skills", [])

    if not question or answer is None:
        raise HTTPException(status_code=400, detail="question and answer are required")

    result = recommendation_engine.evaluate_interview_answer(question, answer, skills)
    return result

@router.post("/recommendations/improve", response_model=List[ResumeImprovement])
async def get_resume_improvements(data: dict):
    """Get resume improvement suggestions"""
    resume_id = data.get("resume_id")
    
    if not resume_id:
        raise HTTPException(status_code=400, detail="resume_id is required")
    
    # Get resume
    collection = get_resumes_collection()
    resume = await collection.find_one({"_id": resume_id})
    
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Detect sections
    sections = resume_parser.detect_sections(resume["text"])
    
    # Generate improvements
    improvements = recommendation_engine.generate_resume_improvements(
        resume["text"],
        sections
    )
    
    return improvements
