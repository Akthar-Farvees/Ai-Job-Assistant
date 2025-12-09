from typing import List
import re

class JobClassifier:
    """Classify job descriptions using pattern matching"""
    
    def __init__(self):
        # No model loading needed - using pattern matching
        pass
        
    def classify_job_level(self, job_description: str) -> str:
        """Classify job seniority level"""
        # Look for keywords
        text_lower = job_description.lower()
        
        if any(word in text_lower for word in ["senior", "sr.", "lead", "principal"]):
            return "Senior"
        elif any(word in text_lower for word in ["junior", "entry", "graduate", "intern"]):
            return "Entry-Level"
        elif any(word in text_lower for word in ["manager", "director", "vp", "executive"]):
            return "Executive"
        else:
            return "Mid-Level"
    
    def classify_job_domain(self, job_description: str) -> str:
        """Classify job domain/industry using keywords"""
        text_lower = job_description.lower()
        
        # Domain keywords
        domain_keywords = {
            "Data Science": ["data scien", "machine learning", "ml engineer", "ai", "analytics", "data analyst"],
            "DevOps": ["devops", "infrastructure", "cloud engineer", "sre", "kubernetes", "docker"],
            "Software Development": ["software", "developer", "engineer", "programming", "backend", "frontend", "full stack"],
            "Product Management": ["product manager", "product owner", "scrum master", "agile"],
            "Design": ["designer", "ux", "ui", "graphic", "visual"],
            "Marketing": ["marketing", "seo", "content", "social media"],
            "Finance": ["finance", "accounting", "financial", "analyst"],
            "Healthcare": ["healthcare", "medical", "clinical", "patient"],
            "Education": ["teacher", "education", "training", "instructor"],
        }
        
        # Check for keyword matches
        for domain, keywords in domain_keywords.items():
            if any(kw in text_lower for kw in keywords):
                return domain
        
        return "Software Development"  # Default
    
    def extract_requirements(self, job_description: str) -> List[str]:
        """Extract key requirements from job description"""
        requirements = []
        
        # Split into sentences
        sentences = re.split(r'[.!?\n]', job_description)
        
        # Look for requirement indicators
        requirement_patterns = [
            r'(required|must have|need|necessary)',
            r'(experience with|proficiency in|knowledge of)',
            r'(minimum|at least|\d+ years)',
        ]
        
        for sentence in sentences:
            sentence = sentence.strip()
            if any(re.search(pattern, sentence.lower()) for pattern in requirement_patterns):
                if 10 < len(sentence) < 200:
                    requirements.append(sentence)
        
        return requirements[:10]  # Return top 10
