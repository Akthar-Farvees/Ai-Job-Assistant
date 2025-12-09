"""
Advanced NLP-based Job Description Classifier
Uses NLP techniques to classify job descriptions and extract key requirements
"""

import re
from typing import List, Dict, Tuple
from collections import Counter
import numpy as np


class AdvancedJobClassifier:
    """Advanced job classification using NLP and pattern matching"""
    
    # Comprehensive job domain keywords
    JOB_DOMAINS = {
        "Data Science & Analytics": {
            "keywords": ["data science", "data analysis", "analytics", "machine learning", 
                        "big data", "statistical", "prediction", "data mining", "data engineer"],
            "skills": ["python", "r", "sql", "tensorflow", "spark", "hadoop", "tableau", "power bi"],
            "responsibilities": ["analyze", "model", "predict", "visualize", "optimize", "pipeline"]
        },
        "Backend Development": {
            "keywords": ["backend", "server", "api", "database", "infrastructure", 
                        "microservice", "system design", "full stack"],
            "skills": ["python", "java", "node.js", "go", "rust", "postgresql", "mongodb", "docker"],
            "responsibilities": ["design", "develop", "optimize", "deploy", "maintain", "scale"]
        },
        "Frontend Development": {
            "keywords": ["frontend", "ui", "ux", "web", "client", "react", "angular", 
                        "responsive", "user interface"],
            "skills": ["javascript", "typescript", "react", "vue", "angular", "css", "html"],
            "responsibilities": ["build", "develop", "design", "implement", "optimize"]
        },
        "DevOps & Cloud": {
            "keywords": ["devops", "cloud", "aws", "azure", "gcp", "kubernetes", 
                        "infrastructure", "ci/cd", "deployment", "automation"],
            "skills": ["docker", "kubernetes", "aws", "terraform", "ansible", "jenkins", "gitlab"],
            "responsibilities": ["deploy", "maintain", "optimize", "automate", "monitor", "scale"]
        },
        "Mobile Development": {
            "keywords": ["mobile", "ios", "android", "native", "react native", 
                        "flutter", "app development"],
            "skills": ["swift", "kotlin", "java", "react native", "flutter", "xcode"],
            "responsibilities": ["develop", "design", "optimize", "deploy", "maintain"]
        },
        "Machine Learning Engineering": {
            "keywords": ["machine learning", "deep learning", "nlp", "computer vision", 
                        "ml engineer", "ai", "neural network"],
            "skills": ["python", "tensorflow", "pytorch", "keras", "nlp", "opencv"],
            "responsibilities": ["design", "train", "optimize", "evaluate", "deploy", "experiment"]
        },
        "Product Management": {
            "keywords": ["product manager", "product owner", "scrum", "agile", 
                        "roadmap", "strategy"],
            "skills": ["communication", "leadership", "analytics", "user research", "prioritization"],
            "responsibilities": ["define", "prioritize", "manage", "communicate", "collaborate"]
        },
        "Quality Assurance": {
            "keywords": ["qa", "quality assurance", "testing", "test automation", 
                        "quality engineer", "qe"],
            "skills": ["selenium", "pytest", "jest", "testing", "automation", "bug tracking"],
            "responsibilities": ["test", "automate", "verify", "validate", "document"]
        },
        "System Administration": {
            "keywords": ["system admin", "sysadmin", "network", "infrastructure", 
                        "linux", "windows server"],
            "skills": ["linux", "windows", "networking", "ansible", "bash", "scripting"],
            "responsibilities": ["manage", "maintain", "monitor", "configure", "troubleshoot"]
        },
        "Security Engineering": {
            "keywords": ["security", "cybersecurity", "infosec", "penetration testing", 
                        "security engineer"],
            "skills": ["security", "cryptography", "penetration testing", "firewalls", "audit"],
            "responsibilities": ["secure", "protect", "audit", "analyze", "implement"]
        }
    }
    
    # Job seniority level indicators
    SENIORITY_LEVELS = {
        "Entry-Level": {
            "keywords": ["junior", "entry-level", "entry level", "graduate", "intern", 
                        "0-2 years", "recent graduate", "entry"],
            "yoe_range": (0, 2)
        },
        "Mid-Level": {
            "keywords": ["mid-level", "mid level", "2-5 years", "experienced", 
                        "intermediate", "specialist"],
            "yoe_range": (2, 5)
        },
        "Senior": {
            "keywords": ["senior", "sr.", "sr ", "5-10 years", "lead", "principal", 
                        "expert", "architect"],
            "yoe_range": (5, 10)
        },
        "Executive": {
            "keywords": ["director", "vp", "cto", "cfo", "ceo", "executive", 
                        "chief", "10+ years"],
            "yoe_range": (10, 50)
        }
    }
    
    # Industry classifications
    INDUSTRIES = {
        "Technology": ["software", "tech", "saas", "startup", "engineering", "it", "web"],
        "Finance": ["banking", "financial", "fintech", "investment", "insurance"],
        "Healthcare": ["healthcare", "medical", "pharmaceutical", "hospital", "clinic"],
        "E-commerce": ["retail", "ecommerce", "marketplace", "shopping", "commerce"],
        "Education": ["education", "edtech", "university", "training", "learning"],
        "Telecommunications": ["telecom", "internet", "connectivity", "mobile"],
        "Manufacturing": ["manufacturing", "industrial", "automation", "production"],
        "Government": ["government", "federal", "public", "civil service"],
        "Consulting": ["consulting", "consultant", "professional services"],
        "Media & Entertainment": ["media", "entertainment", "gaming", "streaming"]
    }
    
    def __init__(self):
        self.job_domains = self.JOB_DOMAINS
        self.seniority_levels = self.SENIORITY_LEVELS
        self.industries = self.INDUSTRIES
    
    def classify_job(self, job_description: str) -> Dict:
        """
        Comprehensive job classification
        
        Args:
            job_description: Full job description text
            
        Returns:
            Dictionary with classification results
        """
        text_lower = job_description.lower()
        
        return {
            "domain": self.classify_domain(job_description),
            "seniority": self.classify_seniority(job_description),
            "industry": self.classify_industry(job_description),
            "key_requirements": self.extract_key_requirements(job_description),
            "required_skills": self.extract_required_skills(job_description),
            "nice_to_have_skills": self.extract_nice_to_have_skills(job_description),
            "responsibilities": self.extract_responsibilities(job_description),
            "qualifications": self.extract_qualifications(job_description),
            "education_requirement": self.extract_education_requirement(job_description),
            "experience_requirement": self.extract_experience_requirement(job_description),
            "salary_range": self.extract_salary_range(job_description),
            "remote_type": self.classify_remote_type(job_description)
        }
    
    def classify_domain(self, job_description: str) -> Dict:
        """Classify job domain with confidence scores"""
        text_lower = job_description.lower()
        domain_scores = {}
        
        for domain, config in self.job_domains.items():
            # Calculate keyword match score
            keyword_matches = sum(1 for kw in config["keywords"] if kw in text_lower)
            skill_matches = sum(1 for skill in config["skills"] if skill in text_lower)
            responsibility_matches = sum(1 for resp in config["responsibilities"] if resp in text_lower)
            
            # Weighted score
            total_score = (
                keyword_matches * 0.5 +
                skill_matches * 0.3 +
                responsibility_matches * 0.2
            )
            
            domain_scores[domain] = {
                "score": total_score,
                "keyword_matches": keyword_matches,
                "skill_matches": skill_matches,
                "responsibility_matches": responsibility_matches
            }
        
        # Sort by score
        sorted_domains = sorted(domain_scores.items(), key=lambda x: x[1]["score"], reverse=True)
        
        return {
            "primary_domain": sorted_domains[0][0] if sorted_domains[0][1]["score"] > 0 else "General Technology",
            "confidence": round(sorted_domains[0][1]["score"] / max(1, max(v["score"] for v in domain_scores.values())) * 100, 1),
            "top_domains": [
                {"domain": domain, "score": round(data["score"], 2)}
                for domain, data in sorted_domains[:3]
            ],
            "domain_details": domain_scores
        }
    
    def classify_seniority(self, job_description: str) -> Dict:
        """Classify job seniority level"""
        text_lower = job_description.lower()
        
        seniority_scores = {}
        for level, config in self.seniority_levels.items():
            matches = sum(1 for kw in config["keywords"] if kw in text_lower)
            seniority_scores[level] = matches
        
        # Also analyze years of experience mentioned
        yoe_pattern = re.findall(r'(\d+)\+?\s*(year|yr)', text_lower)
        if yoe_pattern:
            max_yoe = max([int(m[0]) for m in yoe_pattern])
            # Map years to level
            for level, config in self.seniority_levels.items():
                if config["yoe_range"][0] <= max_yoe <= config["yoe_range"][1]:
                    seniority_scores[level] += 5
        
        best_level = max(seniority_scores, key=seniority_scores.get)
        
        return {
            "level": best_level,
            "scores": seniority_scores,
            "years_of_experience_mentioned": max_yoe if yoe_pattern else None
        }
    
    def classify_industry(self, job_description: str) -> Dict:
        """Classify job industry"""
        text_lower = job_description.lower()
        
        industry_scores = {}
        for industry, keywords in self.industries.items():
            matches = sum(1 for kw in keywords if kw in text_lower)
            industry_scores[industry] = matches
        
        sorted_industries = sorted(industry_scores.items(), key=lambda x: x[1], reverse=True)
        
        return {
            "primary_industry": sorted_industries[0][0] if sorted_industries[0][1] > 0 else "Technology",
            "top_industries": [
                {"industry": ind, "matches": count}
                for ind, count in sorted_industries[:3] if count > 0
            ]
        }
    
    def extract_required_skills(self, job_description: str) -> List[str]:
        """Extract required skills (must-haves)"""
        text_lower = job_description.lower()
        found_skills = set()
        
        # Look for required skill indicators
        required_patterns = [
            r'required.*?[:\-]\s*([^.!?\n]+)',
            r'must have[:\-]\s*([^.!?\n]+)',
            r'requirements[:\-]?\s*([^.!?\n]+)',
            r'required skills[:\-]\s*([^.!?\n]+)',
        ]
        
        # Extract all skills mentioned
        all_skills = set()
        for domain_config in self.job_domains.values():
            for skill in domain_config["skills"]:
                if skill in text_lower:
                    all_skills.add(skill.title())
        
        # Prioritize skills in "required" sections
        for pattern in required_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            for match in matches:
                for skill in all_skills:
                    if skill.lower() in match.lower():
                        found_skills.add(skill)
        
        return sorted(list(found_skills))
    
    def extract_nice_to_have_skills(self, job_description: str) -> List[str]:
        """Extract nice-to-have skills"""
        text_lower = job_description.lower()
        found_skills = set()
        
        # Look for nice-to-have indicators
        nice_patterns = [
            r'preferred[:\-]\s*([^.!?\n]+)',
            r'nice to have[:\-]\s*([^.!?\n]+)',
            r'bonus[:\-]\s*([^.!?\n]+)',
            r'helpful[:\-]\s*([^.!?\n]+)',
        ]
        
        all_skills = set()
        for domain_config in self.job_domains.values():
            for skill in domain_config["skills"]:
                if skill in text_lower:
                    all_skills.add(skill.title())
        
        for pattern in nice_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            for match in matches:
                for skill in all_skills:
                    if skill.lower() in match.lower():
                        found_skills.add(skill)
        
        return sorted(list(found_skills))
    
    def extract_responsibilities(self, job_description: str) -> List[str]:
        """Extract key responsibilities"""
        text_lower = job_description.lower()
        responsibilities = []
        
        # Look for responsibility sections
        resp_pattern = r'responsibilities[:\s]*([^.!?]*(?:[.!?][^.!?]*)*)'
        matches = re.findall(resp_pattern, text_lower, re.IGNORECASE)
        
        if not matches:
            # Alternative: look for bullet points
            lines = job_description.split('\n')
            for line in lines:
                if any(char in line for char in ['•', '-', '*']) and 5 < len(line) < 200:
                    responsibilities.append(line.strip('•-* '))
        else:
            # Parse responsibilities section
            resp_text = matches[0] if matches else ""
            sentences = re.split(r'[.!?]', resp_text)
            for sent in sentences:
                sent = sent.strip()
                if 10 < len(sent) < 150:
                    responsibilities.append(sent)
        
        return responsibilities[:10]  # Top 10
    
    def extract_qualifications(self, job_description: str) -> List[str]:
        """Extract required qualifications"""
        text_lower = job_description.lower()
        qualifications = []
        
        # Look for qualifications section
        qual_pattern = r'qualifications[:\s]*([^.!?]*(?:[.!?][^.!?]*)*)'
        matches = re.findall(qual_pattern, text_lower, re.IGNORECASE)
        
        if matches:
            qual_text = matches[0]
            lines = qual_text.split('\n')
            for line in lines:
                line = line.strip('•-* ').strip()
                if 5 < len(line) < 150:
                    qualifications.append(line)
        
        return qualifications[:8]
    
    def extract_key_requirements(self, job_description: str) -> List[str]:
        """Extract key requirements"""
        text_lower = job_description.lower()
        requirements = []
        
        # Pattern-based extraction
        req_patterns = [
            r'required[:\s]+([^.!?]*)',
            r'must[:\s]+([^.!?]*)',
            r'need[:\s]+([^.!?]*)',
        ]
        
        for pattern in req_patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                if 5 < len(match) < 150:
                    requirements.append(match.strip())
        
        return requirements[:10]
    
    def extract_education_requirement(self, job_description: str) -> str:
        """Extract education requirement"""
        text_lower = job_description.lower()
        
        if re.search(r"master['s]*\s+degree", text_lower):
            return "Master's Degree"
        elif re.search(r"bachelor['s]*\s+degree", text_lower):
            return "Bachelor's Degree"
        elif re.search(r"high school|diploma", text_lower):
            return "High School"
        elif re.search(r"phd|doctorate", text_lower):
            return "PhD"
        else:
            return "Not specified"
    
    def extract_experience_requirement(self, job_description: str) -> Dict:
        """Extract experience requirement"""
        text_lower = job_description.lower()
        
        # Look for year ranges
        yoe_matches = re.findall(r'(\d+)\+?\s*(?:to|-)\s*(\d+)\+?\s*years', text_lower)
        if yoe_matches:
            min_yoe, max_yoe = yoe_matches[0]
            return {
                "min_years": int(min_yoe),
                "max_years": int(max_yoe),
                "range": f"{min_yoe}-{max_yoe} years"
            }
        
        # Single number
        yoe_single = re.findall(r'(\d+)\+?\s*years?\s*(?:of\s*)?(?:experience|exp)', text_lower)
        if yoe_single:
            years = int(yoe_single[0])
            return {
                "min_years": years,
                "range": f"{years}+ years",
                "description": "At least" if "at least" in text_lower or "minimum" in text_lower else "Around"
            }
        
        return {"min_years": 0, "range": "Not specified"}
    
    def extract_salary_range(self, job_description: str) -> Dict:
        """Extract salary range if mentioned"""
        text_lower = job_description.lower()
        
        # Common salary patterns
        salary_patterns = [
            r'\$(\d{3,})\s*(?:k|K)?(?:\s*(?:to|-)\s*\$?(\d{3,}))',
            r'(\d{2,3})k\s*(?:to|-)\s*(\d{2,3})k',
        ]
        
        for pattern in salary_patterns:
            matches = re.findall(pattern, text_lower)
            if matches:
                low, high = matches[0]
                return {
                    "range": f"${low}K - ${high}K",
                    "currency": "USD",
                    "found": True
                }
        
        return {"range": "Not specified", "found": False}
    
    def classify_remote_type(self, job_description: str) -> str:
        """Classify remote work type"""
        text_lower = job_description.lower()
        
        if re.search(r'fully remote|100% remote|work from home', text_lower):
            return "Fully Remote"
        elif re.search(r'hybrid|remote.*days|days.*remote', text_lower):
            return "Hybrid"
        elif re.search(r'onsite|on-site|in-person|office', text_lower):
            return "On-Site"
        else:
            return "Not specified"
