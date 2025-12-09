"""
Advanced Resume Analysis Service
Analyzes resume structure, content quality, and provides detailed improvement suggestions
"""

import re
from typing import Dict, List, Tuple
from collections import Counter


class AdvancedResumeAnalyzer:
    """Advanced resume analysis with detailed insights and recommendations"""
    
    # Comprehensive skill categories
    SKILL_CATEGORIES = {
        "Programming Languages": [
            "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "php",
            "go", "rust", "swift", "kotlin", "scala", "r", "matlab", "perl", "bash"
        ],
        "Web Technologies": [
            "html", "css", "react", "angular", "vue", "node.js", "express", "django",
            "flask", "fastapi", "spring", "asp.net", "next.js", "nuxt.js", "svelte"
        ],
        "Databases": [
            "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
            "oracle", "dynamodb", "cassandra", "neo4j", "firebase", "sqlite"
        ],
        "Cloud & DevOps": [
            "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "gitlab",
            "terraform", "ansible", "ci/cd", "github actions", "heroku", "digitalocean"
        ],
        "Data Science & ML": [
            "machine learning", "deep learning", "tensorflow", "pytorch", "keras",
            "scikit-learn", "pandas", "numpy", "nlp", "computer vision", "nlp",
            "data analysis", "big data", "spark", "hadoop"
        ],
        "Testing & QA": [
            "junit", "pytest", "selenium", "cypress", "jest", "mocha", "testing",
            "qa", "automation", "tdd", "bdd", "unit testing"
        ],
        "Tools & Platforms": [
            "git", "jira", "confluence", "slack", "figma", "photoshop",
            "xcode", "visual studio", "intellij", "postman"
        ]
    }
    
    # Strong action verbs for resume
    STRONG_ACTION_VERBS = {
        "Led", "Managed", "Directed", "Oversaw", "Supervised",
        "Developed", "Created", "Built", "Designed", "Engineered",
        "Implemented", "Deployed", "Launched", "Executed", "Delivered",
        "Optimized", "Improved", "Enhanced", "Accelerated", "Streamlined",
        "Increased", "Grew", "Expanded", "Scaled", "Boosted",
        "Achieved", "Accomplished", "Exceeded", "Surpassed", "Attained",
        "Analyzed", "Evaluated", "Assessed", "Examined", "Researched",
        "Collaborated", "Partnered", "Coordinated", "Liaised", "Communicated"
    }
    
    WEAK_ACTION_VERBS = [
        "did", "worked on", "responsible for", "was in charge of",
        "helped with", "involved in", "participated in", "was part of"
    ]
    
    def __init__(self):
        self.skill_categories = self.SKILL_CATEGORIES
        self.strong_verbs = self.STRONG_ACTION_VERBS
        self.weak_verbs = self.WEAK_ACTION_VERBS
    
    def analyze_missing_skills(self, resume_text: str, job_description: str = None) -> Dict:
        """
        Analyze resume and identify missing skills based on industry standards
        
        Args:
            resume_text: Full resume text
            job_description: Optional job description to match against
            
        Returns:
            Dict with missing skills by category and recommendations
        """
        resume_lower = resume_text.lower()
        
        # Extract skills from resume
        resume_skills = self._extract_skills_from_text(resume_text)
        
        # Identify missing skills by category
        missing_by_category = {}
        for category, skills in self.skill_categories.items():
            found = [s for s in skills if s in resume_lower]
            missing = [s for s in skills if s not in resume_lower]
            
            if missing:
                missing_by_category[category] = {
                    "missing": missing[:5],  # Top 5 missing
                    "found_count": len(found),
                    "total_count": len(skills),
                    "coverage": round(len(found) / len(skills) * 100, 1)
                }
        
        # If job description provided, prioritize matching skills
        priority_skills = []
        if job_description:
            job_lower = job_description.lower()
            for skill in set([s for skills in self.skill_categories.values() for s in skills]):
                if skill in job_lower and skill not in resume_lower:
                    priority_skills.append(skill)
        
        return {
            "current_skills_count": len(resume_skills),
            "current_skills": resume_skills,
            "missing_by_category": missing_by_category,
            "priority_missing_skills": priority_skills[:10],
            "skill_gap_analysis": self._calculate_skill_gap(resume_skills, priority_skills)
        }
    
    def _extract_skills_from_text(self, text: str) -> List[str]:
        """Extract skills from resume text"""
        text_lower = text.lower()
        found_skills = set()
        
        for category_skills in self.skill_categories.values():
            for skill in category_skills:
                if skill in text_lower:
                    found_skills.add(skill.title())
        
        return sorted(list(found_skills))
    
    def _calculate_skill_gap(self, current_skills: List[str], required_skills: List[str]) -> Dict:
        """Calculate skill gap metrics"""
        if not required_skills:
            return {"gap_score": 0, "coverage": 100.0}
        
        matches = [s for s in required_skills if s.lower() in [c.lower() for c in current_skills]]
        coverage = round(len(matches) / len(required_skills) * 100, 1) if required_skills else 0
        gap_score = round((len(required_skills) - len(matches)) / len(required_skills) * 100, 1)
        
        return {
            "gap_score": gap_score,
            "coverage": coverage,
            "matched_skills": matches,
            "skills_to_acquire": [s for s in required_skills if s.lower() not in [c.lower() for c in current_skills]]
        }
    
    def detect_missing_sections(self, text: str) -> Dict:
        """
        Detect missing resume sections with detailed analysis
        """
        text_lower = text.lower()
        
        sections_info = {
            "Professional Summary": {
                "patterns": [r"(summary|objective|profile|about me|professional summary)"],
                "importance": "Critical",
                "description": "Brief overview of career objectives and key qualifications"
            },
            "Contact Information": {
                "patterns": [r"(email|phone|linkedin|github|website|contact)"],
                "importance": "Critical",
                "description": "Phone, email, LinkedIn profile, and location"
            },
            "Work Experience": {
                "patterns": [r"(experience|employment|work history|professional experience)"],
                "importance": "Critical",
                "description": "Previous positions with achievements and responsibilities"
            },
            "Education": {
                "patterns": [r"(education|academic|qualification|degree|university|college)"],
                "importance": "Critical",
                "description": "Degree, institution, and relevant coursework"
            },
            "Technical Skills": {
                "patterns": [r"(skills|technical skills|competencies|expertise)"],
                "importance": "Critical",
                "description": "Languages, tools, and technologies"
            },
            "Projects": {
                "patterns": [r"(projects|portfolio|personal projects)"],
                "importance": "High",
                "description": "Notable projects demonstrating skills"
            },
            "Certifications": {
                "patterns": [r"(certifications|certificates|licenses|certified)"],
                "importance": "Medium",
                "description": "Professional certifications and licenses"
            },
            "Achievements & Awards": {
                "patterns": [r"(achievements|awards|recognition|honors)"],
                "importance": "Medium",
                "description": "Notable awards and recognitions"
            },
            "Volunteer Experience": {
                "patterns": [r"(volunteer|volunteering|community)"],
                "importance": "Low",
                "description": "Volunteer work and community involvement"
            },
            "Publications & Articles": {
                "patterns": [r"(publications|articles|blog|published)"],
                "importance": "Low",
                "description": "Published work and technical articles"
            }
        }
        
        found_sections = {}
        missing_sections = {}
        
        for section, info in sections_info.items():
            found = any(
                re.search(pattern, text_lower)
                for pattern in info["patterns"]
            )
            
            if found:
                found_sections[section] = info
            else:
                missing_sections[section] = info
        
        return {
            "found_sections": list(found_sections.keys()),
            "found_count": len(found_sections),
            "missing_sections": list(missing_sections.keys()),
            "missing_count": len(missing_sections),
            "critical_missing": [s for s, info in missing_sections.items() if info["importance"] == "Critical"],
            "missing_details": missing_sections
        }
    
    def analyze_content_quality(self, text: str) -> Dict:
        """Analyze resume content quality"""
        metrics = {}
        
        # Word count analysis
        words = text.split()
        metrics["word_count"] = len(words)
        metrics["word_count_assessment"] = (
            "Too short (add more details)" if len(words) < 400
            else "Optimal" if len(words) <= 800
            else "Too long (consider condensing)"
        )
        
        # Action verb analysis
        text_lower = text.lower()
        strong_verb_count = sum(1 for verb in self.strong_verbs if verb.lower() in text_lower)
        weak_verb_count = sum(1 for verb in self.weak_verbs if verb in text_lower)
        
        metrics["strong_action_verbs"] = {
            "count": strong_verb_count,
            "assessment": "Good" if strong_verb_count >= 8 else "Needs improvement"
        }
        metrics["weak_action_verbs"] = {
            "count": weak_verb_count,
            "assessment": "Replace with stronger verbs" if weak_verb_count > 0 else "Excellent"
        }
        
        # Quantifiable achievement analysis
        numbers_found = len(re.findall(r'\d+', text))
        metrics["quantifiable_metrics"] = {
            "count": numbers_found,
            "assessment": "Strong" if numbers_found >= 5 else "Improve by adding metrics"
        }
        
        # Keyword density for technical content
        metrics["keyword_diversity"] = self._analyze_keyword_diversity(text)
        
        # ATS-friendly assessment
        metrics["ats_score"] = self._calculate_ats_friendliness(text)
        
        return metrics
    
    def _analyze_keyword_diversity(self, text: str) -> Dict:
        """Analyze keyword diversity in resume"""
        words = [w.lower() for w in re.findall(r'\b\w{4,}\b', text)]
        unique_words = len(set(words))
        total_words = len(words)
        
        return {
            "unique_keywords": unique_words,
            "total_keywords": total_words,
            "diversity_ratio": round(unique_words / total_words * 100, 1) if total_words > 0 else 0,
            "assessment": "Good" if unique_words / total_words > 0.5 else "Improve variety"
        }
    
    def _calculate_ats_friendliness(self, text: str) -> Dict:
        """Calculate ATS friendliness score"""
        score = 100
        issues = []
        
        # Check for proper formatting
        if len(re.findall(r'[^\x00-\x7F]', text)) > 10:
            score -= 20
            issues.append("Contains special characters that may not parse correctly")
        
        # Check for proper section headers
        if len(re.findall(r'^[A-Z][A-Z\s]+$', text, re.MULTILINE)) < 3:
            score -= 15
            issues.append("Missing clear section headers")
        
        # Check for excessive formatting
        if len(re.findall(r'[\*\-\#\^]', text)) > 20:
            score -= 10
            issues.append("May contain too many special formatting characters")
        
        # Check for email and phone
        if not re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text):
            score -= 10
            issues.append("No email address found")
        
        return {
            "score": max(score, 0),
            "issues": issues,
            "assessment": "Excellent" if score >= 80 else "Good" if score >= 60 else "Needs improvement"
        }
    
    def generate_detailed_recommendations(self, analysis: Dict) -> List[Dict]:
        """Generate detailed improvement recommendations"""
        recommendations = []
        
        # Section-based recommendations
        if analysis.get("critical_missing"):
            for section in analysis["critical_missing"]:
                recommendations.append({
                    "priority": "High",
                    "section": section,
                    "action": f"Add {section.lower()} section",
                    "benefit": "Critical for ATS systems and recruiter review",
                    "example": self._get_section_example(section)
                })
        
        # Skill-based recommendations
        if analysis.get("priority_missing_skills"):
            recommendations.append({
                "priority": "High",
                "section": "Skills",
                "action": "Add missing in-demand skills",
                "skills": analysis["priority_missing_skills"][:5],
                "benefit": "Increase job match rate and ATS ranking"
            })
        
        # Content quality recommendations
        content_quality = analysis.get("content_quality", {})
        
        if content_quality.get("weak_action_verbs", {}).get("count", 0) > 0:
            recommendations.append({
                "priority": "Medium",
                "section": "Experience",
                "action": "Replace weak action verbs with strong ones",
                "current": self.weak_verbs,
                "suggested": list(self.strong_verbs)[:10],
                "benefit": "Improve readability and impact"
            })
        
        if content_quality.get("quantifiable_metrics", {}).get("count", 0) < 5:
            recommendations.append({
                "priority": "Medium",
                "section": "Experience",
                "action": "Add quantifiable metrics and achievements",
                "examples": [
                    "Increased efficiency by X%",
                    "Reduced costs by X%",
                    "Managed team of X people",
                    "Improved performance by X times",
                    "Delivered X projects on time"
                ],
                "benefit": "Demonstrate concrete impact and value"
            })
        
        return recommendations
    
    def _get_section_example(self, section: str) -> str:
        """Get example content for missing sections"""
        examples = {
            "Professional Summary": "Results-driven Software Engineer with 5+ years of experience in full-stack development, cloud infrastructure, and team leadership. Proven track record of delivering scalable solutions and mentoring junior developers.",
            "Contact Information": "Email: your.email@example.com | Phone: +1 (XXX) XXX-XXXX | LinkedIn: linkedin.com/in/yourprofile | GitHub: github.com/yourprofile",
            "Work Experience": "Senior Software Engineer | Tech Company | Jan 2021 - Present\n- Led development of microservices architecture, reducing deployment time by 60%\n- Mentored 5 junior developers, improving team productivity by 40%\n- Implemented CI/CD pipeline using GitHub Actions, cutting release cycles from 2 weeks to 3 days",
            "Education": "Master of Science in Computer Science | University Name | 2020\nBachelor of Science in Computer Engineering | University Name | 2018",
            "Technical Skills": "Languages: Python, JavaScript, Java | Web: React, Node.js, FastAPI | Databases: PostgreSQL, MongoDB | Cloud: AWS, Docker, Kubernetes",
            "Projects": "AI Resume Analyzer | GitHub Link | 2024\nBuilt end-to-end AI system using NLP and ML for resume analysis and job matching.",
            "Certifications": "AWS Certified Solutions Architect - Professional | 2023\nGoogle Cloud Professional Data Engineer | 2022"
        }
        return examples.get(section, "")
