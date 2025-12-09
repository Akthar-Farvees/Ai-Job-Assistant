from sentence_transformers import SentenceTransformer, util
from typing import List, Dict
import numpy as np

class SimilarityMatcher:
    """Match resumes with job descriptions using embeddings"""
    
    def __init__(self):
        self.model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    
    def calculate_similarity(self, resume_text: str, job_description: str) -> float:
        """Calculate semantic similarity between resume and job"""
        # Generate embeddings
        resume_embedding = self.model.encode(resume_text, convert_to_tensor=True)
        job_embedding = self.model.encode(job_description, convert_to_tensor=True)
        
        # Calculate cosine similarity
        similarity = util.pytorch_cos_sim(resume_embedding, job_embedding)
        
        return float(similarity.item())
    
    def match_skills(
        self, 
        resume_skills: List[str], 
        job_skills: List[str]
    ) -> Dict[str, List[str]]:
        """Match skills between resume and job"""
        resume_skills_lower = [s.lower() for s in resume_skills]
        job_skills_lower = [s.lower() for s in job_skills]
        
        matching = []
        missing = []
        
        for job_skill in job_skills:
            if job_skill.lower() in resume_skills_lower:
                matching.append(job_skill)
            else:
                missing.append(job_skill)
        
        return {
            "matching": matching,
            "missing": missing
        }
    
    def calculate_match_score(
        self,
        resume_text: str,
        job_description: str,
        resume_skills: List[str],
        job_skills: List[str]
    ) -> float:
        """Calculate overall match score"""
        # Semantic similarity (60% weight)
        semantic_score = self.calculate_similarity(resume_text, job_description) * 0.6
        
        # Skill match (40% weight)
        if len(job_skills) > 0:
            matching = sum(1 for js in job_skills if js.lower() in [rs.lower() for rs in resume_skills])
            skill_score = (matching / len(job_skills)) * 0.4
        else:
            skill_score = 0.2
        
        total_score = semantic_score + skill_score
        
        return round(total_score, 2)
