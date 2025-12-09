from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ResumeSection(BaseModel):
    name: str
    found: bool
    content: Optional[str] = None

class ResumeAnalysisResult(BaseModel):
    id: str
    sections: List[ResumeSection]
    skills: List[str]
    missing_sections: List[str]
    ats_score: float

class JobMatchResult(BaseModel):
    match_score: float
    matching_skills: List[str]
    missing_skills: List[str]
    job_level: str
    job_domain: str
    key_requirements: List[str]

class SkillRecommendation(BaseModel):
    skill: str
    priority: str  # 'high', 'medium', 'low'
    resources: List[str]

class InterviewQuestion(BaseModel):
    question: str
    category: str
    difficulty: str

class ResumeImprovement(BaseModel):
    section: str
    current: str
    suggestion: str
    impact: str  # 'high', 'medium', 'low'

class ResumeUploadResponse(BaseModel):
    resume_id: str
    text: str

class JobAnalysisResult(BaseModel):
    job_level: str
    job_domain: str
    key_requirements: List[str]
    required_skills: List[str]
