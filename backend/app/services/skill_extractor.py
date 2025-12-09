from typing import List, Set
import re

class SkillExtractor:
    """Extract skills from text using pattern matching"""
    
    def __init__(self):
        self.technical_skills = self._load_technical_skills()
        self.soft_skills = self._load_soft_skills()
    
    def _load_technical_skills(self) -> Set[str]:
        """Load common technical skills"""
        return {
            # Programming Languages
            "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "php",
            "go", "rust", "swift", "kotlin", "scala", "r", "matlab",
            
            # Web Technologies
            "html", "css", "react", "angular", "vue", "node.js", "express", "django",
            "flask", "fastapi", "spring", "asp.net", "next.js", "nuxt.js",
            
            # Databases
            "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
            "oracle", "dynamodb", "cassandra",
            
            # Cloud & DevOps
            "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "gitlab",
            "terraform", "ansible", "ci/cd",
            
            # Data Science & ML
            "machine learning", "deep learning", "tensorflow", "pytorch", "keras",
            "scikit-learn", "pandas", "numpy", "nlp", "computer vision",
            
            # Tools
            "git", "jira", "confluence", "slack", "figma", "photoshop",
        }
    
    def _load_soft_skills(self) -> Set[str]:
        """Load common soft skills"""
        return {
            "leadership", "communication", "teamwork", "problem solving",
            "critical thinking", "creativity", "time management", "adaptability",
            "collaboration", "analytical", "organization", "presentation",
        }
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract all skills from text using pattern matching"""
        text_lower = text.lower()
        found_skills = set()
        
        # Extract technical skills using pattern matching
        for skill in self.technical_skills:
            if skill in text_lower:
                found_skills.add(skill.title())
        
        # Extract soft skills
        for skill in self.soft_skills:
            if skill in text_lower:
                found_skills.add(skill.title())
        
        return sorted(list(found_skills))
