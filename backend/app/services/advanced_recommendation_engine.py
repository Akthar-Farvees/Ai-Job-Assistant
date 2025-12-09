"""
Advanced Recommendation Engine
Generates personalized skill recommendations and practice interview questions
"""

from typing import List, Dict, Tuple
import random


class AdvancedRecommendationEngine:
    """Advanced recommendation system with AI-powered suggestions"""
    
    # Comprehensive learning resources database
    LEARNING_RESOURCES = {
        "Python": {
            "beginner": [
                {"platform": "Codecademy", "link": "https://www.codecademy.com/learn/learn-python", "type": "Interactive Course", "duration": "20 hours"},
                {"platform": "DataCamp", "link": "https://www.datacamp.com/courses/intro-to-python", "type": "Interactive Course", "duration": "4 hours"},
            ],
            "intermediate": [
                {"platform": "Coursera", "link": "https://www.coursera.org/learn/python-functions-files", "type": "Course", "duration": "30 hours"},
                {"platform": "Real Python", "link": "https://realpython.com/", "type": "Tutorials & Articles", "duration": "Self-paced"},
            ],
            "advanced": [
                {"platform": "Udemy", "link": "https://www.udemy.com/course/python-for-everybody/", "type": "Course", "duration": "40 hours"},
                {"platform": "LeetCode", "link": "https://leetcode.com/", "type": "Practice Problems", "duration": "Self-paced"},
            ]
        },
        "React": {
            "beginner": [
                {"platform": "React Official", "link": "https://react.dev/learn", "type": "Official Tutorial", "duration": "15 hours"},
                {"platform": "Scrimba", "link": "https://scrimba.com/learn/learnreact", "type": "Interactive Course", "duration": "10 hours"},
            ],
            "intermediate": [
                {"platform": "Udemy", "link": "https://www.udemy.com/course/react-the-complete-guide/", "type": "Course", "duration": "50 hours"},
                {"platform": "egghead.io", "link": "https://egghead.io/courses", "type": "Video Lessons", "duration": "Self-paced"},
            ]
        },
        "Docker": {
            "beginner": [
                {"platform": "Docker Official", "link": "https://docs.docker.com/get-started/", "type": "Documentation", "duration": "5 hours"},
                {"platform": "KodeKloud", "link": "https://kodekloud.com/courses/docker-labs/", "type": "Hands-on Labs", "duration": "8 hours"},
            ]
        },
        "Kubernetes": {
            "beginner": [
                {"platform": "Kubernetes Official", "link": "https://kubernetes.io/docs/concepts/", "type": "Documentation", "duration": "10 hours"},
                {"platform": "KodeKloud", "link": "https://kodekloud.com/courses/kubernetes-hands-on-labs/", "type": "Hands-on Labs", "duration": "15 hours"},
            ]
        },
        "AWS": {
            "beginner": [
                {"platform": "AWS Training", "link": "https://aws.amazon.com/training/digital/", "type": "Free Courses", "duration": "40 hours"},
                {"platform": "A Cloud Guru", "link": "https://acloudguru.com/", "type": "Courses", "duration": "Varies"},
            ]
        }
    }
    
    # Interview question bank
    INTERVIEW_QUESTIONS = {
        "Behavioral": {
            "Leadership": [
                "Tell me about a time you led a team through a challenging project. What was your approach?",
                "Describe a situation where you had to make a difficult decision that affected your team.",
                "Give an example of when you motivated someone to achieve a goal they thought was impossible.",
                "Tell me about a time you received critical feedback. How did you handle it?",
                "Describe a time you had to influence someone without having direct authority over them.",
            ],
            "Problem Solving": [
                "Walk me through your approach to solving a complex problem.",
                "Tell me about a time you had to solve a problem with limited resources.",
                "Describe a situation where your first approach didn't work. What did you do?",
                "Give an example of when you had to learn something new to solve a problem.",
                "Tell me about a time you identified a problem before it became critical.",
            ],
            "Teamwork": [
                "Describe a time you worked with someone you didn't get along with.",
                "Tell me about a time you helped a colleague succeed.",
                "Describe a situation where you had to compromise with your team.",
                "Give an example of successful collaboration on a complex project.",
                "Tell me about a time you asked for help when you needed it.",
            ],
            "Adaptability": [
                "Tell me about a time you had to adapt to a major change at work.",
                "Describe a situation where you had to work outside your comfort zone.",
                "Give an example of when you changed your approach mid-project.",
                "Tell me about a time you had to learn a new tool or technology quickly.",
                "Describe a situation where you had to prioritize differently than planned.",
            ],
            "Achievement": [
                "Tell me about your greatest professional achievement.",
                "Describe a time you exceeded expectations.",
                "Give an example of when you delivered results under pressure.",
                "Tell me about a project you're proud of. What was your contribution?",
                "Describe a time you achieved something you didn't think was possible.",
            ]
        },
        "Technical": {
            "System Design": [
                "Design a system that can handle 1 million concurrent users. What are the key components?",
                "How would you design a caching layer for a web application?",
                "Explain how you would architect a microservices system.",
                "Design a real-time notification system for a social media platform.",
                "How would you design a scalable URL shortening service?",
            ],
            "Problem Solving": [
                "How would you debug a slow database query?",
                "Explain your approach to finding a memory leak in an application.",
                "How would you handle rate limiting in an API?",
                "What strategy would you use to migrate a monolithic application to microservices?",
                "How would you ensure data consistency in a distributed system?",
            ],
            "Code Quality": [
                "How do you ensure your code is maintainable and scalable?",
                "Describe your testing strategy for a critical feature.",
                "How do you approach code reviews?",
                "What are your best practices for error handling?",
                "How do you document complex code?",
            ]
        },
        "Job-Specific": {
            "Data Science": [
                "Walk me through your approach to a machine learning project from start to finish.",
                "How do you handle imbalanced datasets?",
                "Explain overfitting and how you prevent it.",
                "How do you evaluate the performance of a machine learning model?",
                "Tell me about a time you had to explain complex ML concepts to non-technical stakeholders.",
            ],
            "DevOps": [
                "Describe your CI/CD pipeline architecture.",
                "How do you approach infrastructure as code?",
                "What's your strategy for handling production incidents?",
                "How do you ensure security in your deployment pipeline?",
                "Describe your monitoring and alerting strategy.",
            ],
            "Frontend": [
                "How do you optimize web performance?",
                "Explain your approach to responsive design.",
                "How do you manage state in complex applications?",
                "Describe your testing strategy for frontend code.",
                "How do you ensure accessibility in web applications?",
            ]
        }
    }
    
    # Skill progression paths
    SKILL_PROGRESSION = {
        "Python": {
            "foundational": ["Variables & Data Types", "Functions", "Loops & Conditionals", "Lists & Dictionaries"],
            "intermediate": ["Object-Oriented Programming", "File Handling", "Error Handling", "Modules & Packages"],
            "advanced": ["Decorators", "Generators", "Async Programming", "Performance Optimization"],
            "specialization": {
                "Data Science": ["Pandas", "NumPy", "Matplotlib", "Scikit-learn"],
                "Web": ["Django", "Flask", "FastAPI", "async frameworks"],
                "Automation": ["Selenium", "Requests", "Beautiful Soup", "Paramiko"]
            }
        },
        "JavaScript": {
            "foundational": ["Variables & Scope", "Functions", "DOM", "Events", "ES6 Basics"],
            "intermediate": ["Promises", "Async/Await", "Modules", "Error Handling"],
            "advanced": ["Advanced OOP", "Functional Programming", "Performance", "Web APIs"],
            "specialization": {
                "Frontend": ["React", "Vue", "Angular", "State Management"],
                "Backend": ["Node.js", "Express", "NestJS", "Fastify"],
                "Full Stack": ["MERN", "MEAN", "Next.js", "T3 Stack"]
            }
        }
    }
    
    def __init__(self):
        self.learning_resources = self.LEARNING_RESOURCES
        self.interview_questions = self.INTERVIEW_QUESTIONS
        self.skill_progression = self.SKILL_PROGRESSION
    
    def generate_skill_recommendations(
        self,
        current_skills: List[str],
        target_skills: List[str],
        job_level: str = "Mid-Level",
        job_domain: str = "Software Development"
    ) -> List[Dict]:
        """
        Generate personalized skill recommendations
        
        Args:
            current_skills: List of skills user currently has
            target_skills: List of skills required for target job
            job_level: Seniority level (Entry-Level, Mid-Level, Senior, Executive)
            job_domain: Job domain/specialization
            
        Returns:
            List of skill recommendations with learning paths
        """
        recommendations = []
        
        # Identify missing skills
        current_lower = [s.lower() for s in current_skills]
        missing_skills = [s for s in target_skills if s.lower() not in current_lower]
        
        # Prioritize skills based on job level and domain
        priority_skills = self._prioritize_skills(missing_skills, job_level, job_domain)
        
        for skill in priority_skills[:10]:  # Top 10 recommendations
            recommendation = {
                "skill": skill,
                "priority": self._determine_priority(skill, job_level),
                "difficulty": self._estimate_difficulty(skill),
                "time_to_learn": self._estimate_learning_time(skill, job_level),
                "learning_path": self._create_learning_path(skill),
                "resources": self._get_learning_resources(skill),
                "why_important": self._generate_skill_importance(skill, job_domain),
                "related_skills": self._get_related_skills(skill),
                "projects_to_practice": self._suggest_projects(skill)
            }
            recommendations.append(recommendation)
        
        return recommendations
    
    def _prioritize_skills(self, skills: List[str], job_level: str, domain: str) -> List[str]:
        """Prioritize skills based on job requirements"""
        # High-priority skills that appear across domains
        universal_high_value = ["Python", "JavaScript", "SQL", "Git", "Docker", "AWS"]
        
        # Prioritize: high-value skills first, then alphabetically
        prioritized = sorted(skills, key=lambda x: (
            x.lower() not in [s.lower() for s in universal_high_value],
            x
        ))
        
        return prioritized
    
    def _determine_priority(self, skill: str, job_level: str) -> str:
        """Determine skill priority based on job level"""
        critical_skills = {
            "Entry-Level": ["Python", "JavaScript", "SQL", "Git", "HTML", "CSS"],
            "Mid-Level": ["Python", "JavaScript", "React", "AWS", "Docker", "Database Design"],
            "Senior": ["System Design", "Leadership", "Cloud Architecture", "DevOps"],
            "Executive": ["Strategic Planning", "Team Management", "Business Acumen"]
        }
        
        if skill in critical_skills.get(job_level, []):
            return "Critical"
        elif skill.lower() in ["python", "javascript", "sql", "aws", "git"]:
            return "High"
        else:
            return "Medium"
    
    def _estimate_difficulty(self, skill: str) -> str:
        """Estimate skill difficulty level"""
        easy_skills = ["HTML", "CSS", "SQL Basics", "Git"]
        medium_skills = ["Python", "JavaScript", "React", "Angular", "Docker"]
        hard_skills = ["System Design", "Kubernetes", "Distributed Systems", "Machine Learning"]
        
        skill_lower = skill.lower()
        
        if any(s.lower() in skill_lower for s in easy_skills):
            return "Beginner"
        elif any(s.lower() in skill_lower for s in medium_skills):
            return "Intermediate"
        else:
            return "Advanced"
    
    def _estimate_learning_time(self, skill: str, job_level: str) -> Dict:
        """Estimate time needed to learn a skill"""
        base_times = {
            "Beginner": {"weeks": 2, "hours_per_week": 10},
            "Intermediate": {"weeks": 6, "hours_per_week": 15},
            "Advanced": {"weeks": 12, "hours_per_week": 20},
        }
        
        difficulty = self._estimate_difficulty(skill)
        base = base_times.get(difficulty, base_times["Intermediate"])
        
        return {
            "weeks": base["weeks"],
            "hours_per_week": base["hours_per_week"],
            "total_hours": base["weeks"] * base["hours_per_week"],
            "estimate": f"{base['weeks']} weeks ({base['weeks'] * base['hours_per_week']} hours)"
        }
    
    def _create_learning_path(self, skill: str) -> List[Dict]:
        """Create a structured learning path for a skill"""
        # Example learning path structure
        phases = {
            "Beginner": [
                {"phase": "Fundamentals", "description": "Learn basic concepts and syntax", "duration": "1-2 weeks"},
                {"phase": "Core Concepts", "description": "Master key principles", "duration": "1-2 weeks"},
            ],
            "Intermediate": [
                {"phase": "Fundamentals", "duration": "1 week"},
                {"phase": "Core Concepts", "duration": "2 weeks"},
                {"phase": "Practical Applications", "description": "Apply knowledge to real projects", "duration": "2 weeks"},
            ],
            "Advanced": [
                {"phase": "Fundamentals", "duration": "1 week"},
                {"phase": "Core Concepts", "duration": "2 weeks"},
                {"phase": "Practical Applications", "duration": "3 weeks"},
                {"phase": "Advanced Topics", "description": "Deep dive into complex scenarios", "duration": "3 weeks"},
                {"phase": "Specialization", "description": "Focus on domain-specific applications", "duration": "2 weeks"},
            ]
        }
        
        difficulty = self._estimate_difficulty(skill)
        return phases.get(difficulty, phases["Intermediate"])
    
    def _get_learning_resources(self, skill: str) -> List[Dict]:
        """Get curated learning resources for a skill"""
        difficulty = self._estimate_difficulty(skill)
        
        # Map difficulty to resource level
        level = "beginner" if difficulty == "Beginner" else "intermediate" if difficulty == "Intermediate" else "advanced"
        
        # Return resources if available, otherwise generic ones
        if skill in self.learning_resources:
            return self.learning_resources[skill].get(level, [])
        
        # Generic resources
        return [
            {"platform": "Udemy", "type": "Course", "link": f"https://www.udemy.com/courses/search/?q={skill}"},
            {"platform": "Coursera", "type": "Course", "link": f"https://www.coursera.org/search?query={skill}"},
            {"platform": "Official Documentation", "type": "Docs", "link": f"https://www.google.com/search?q={skill}+documentation"},
            {"platform": "YouTube", "type": "Video Tutorials", "link": f"https://www.youtube.com/results?search_query={skill}+tutorial"},
            {"platform": "Practice Platform", "type": "Hands-on", "link": f"https://www.leetcode.com/"},
        ]
    
    def _generate_skill_importance(self, skill: str, job_domain: str) -> str:
        """Generate explanation of skill importance"""
        importance_map = {
            "Python": "Essential for data science, automation, and backend development. Highly versatile and widely used.",
            "JavaScript": "Fundamental for web development. Enables full-stack development with Node.js.",
            "React": "Industry standard for modern frontend development with large ecosystem and job market.",
            "Docker": "Critical for DevOps and deployment. Ensures consistency across environments.",
            "AWS": "Dominant cloud platform with extensive services. Essential for cloud engineering roles.",
            "System Design": "Critical for senior roles. Demonstrates ability to architect scalable solutions.",
            "Kubernetes": "Essential for modern DevOps. Required for enterprise-scale deployments.",
            "Machine Learning": "Specialized skill with high market value. Opens opportunities in AI/ML domain."
        }
        
        return importance_map.get(skill, f"Important skill for {job_domain} roles. Enhances career opportunities.")
    
    def _get_related_skills(self, skill: str) -> List[str]:
        """Get related skills to learn alongside the main skill"""
        related_map = {
            "Python": ["Data Structures", "Algorithms", "Testing", "Django/Flask"],
            "JavaScript": ["React", "Node.js", "DOM", "Async Programming"],
            "React": ["JavaScript", "State Management", "Component Design"],
            "Docker": ["Kubernetes", "CI/CD", "Linux", "DevOps Practices"],
            "AWS": ["Cloud Architecture", "Networking", "Security"],
            "SQL": ["Database Design", "Query Optimization", "Indexing"],
        }
        
        return related_map.get(skill, [])
    
    def _suggest_projects(self, skill: str) -> List[Dict]:
        """Suggest practice projects for skill mastery"""
        project_ideas = {
            "Python": [
                {"name": "Web Scraper", "difficulty": "Beginner", "description": "Build a web scraper using BeautifulSoup"},
                {"name": "CLI Tool", "difficulty": "Beginner", "description": "Create a command-line utility"},
                {"name": "Data Analysis", "difficulty": "Intermediate", "description": "Analyze real-world datasets"},
            ],
            "JavaScript": [
                {"name": "Todo App", "difficulty": "Beginner", "description": "Build a simple todo application"},
                {"name": "Chat App", "difficulty": "Intermediate", "description": "Create a real-time chat application"},
                {"name": "Dashboard", "difficulty": "Intermediate", "description": "Build an interactive dashboard"},
            ],
            "React": [
                {"name": "E-commerce Site", "difficulty": "Intermediate", "description": "Build a product listing and cart system"},
                {"name": "Social Media Feed", "difficulty": "Intermediate", "description": "Create a social media feed with interactions"},
                {"name": "Project Management Tool", "difficulty": "Advanced", "description": "Build a Trello-like application"},
            ],
        }
        
        return project_ideas.get(skill, [])
    
    def generate_interview_questions(
        self,
        job_domain: str,
        current_skills: List[str],
        difficulty_level: str = "Medium"
    ) -> Dict[str, List[Dict]]:
        """
        Generate practice interview questions
        
        Args:
            job_domain: Job domain (e.g., "Data Science", "Backend Development")
            current_skills: Skills to focus questions on
            difficulty_level: Question difficulty (Easy, Medium, Hard)
            
        Returns:
            Categorized interview questions
        """
        questions_result = {
            "behavioral": [],
            "technical": [],
            "domain_specific": []
        }
        
        # Behavioral questions
        behavioral_categories = ["Leadership", "Problem Solving", "Teamwork", "Adaptability"]
        for category in behavioral_categories:
            if category in self.interview_questions["Behavioral"]:
                questions = self.interview_questions["Behavioral"][category]
                questions_result["behavioral"].extend([
                    {
                        "question": q,
                        "category": category,
                        "difficulty": "Medium",
                        "tip": self._get_question_tip(q, category)
                    }
                    for q in random.sample(questions, min(2, len(questions)))
                ])
        
        # Technical questions
        tech_categories = ["System Design", "Problem Solving", "Code Quality"]
        for category in tech_categories:
            if category in self.interview_questions["Technical"]:
                questions = self.interview_questions["Technical"][category]
                questions_result["technical"].extend([
                    {
                        "question": q,
                        "category": category,
                        "difficulty": difficulty_level,
                        "tip": self._get_question_tip(q, category)
                    }
                    for q in random.sample(questions, min(1, len(questions)))
                ])
        
        # Domain-specific questions
        domain_questions = self.interview_questions.get("Job-Specific", {})
        for skill in current_skills[:3]:
            for specialty, questions in domain_questions.items():
                if specialty.lower() in [s.lower() for s in current_skills]:
                    questions_result["domain_specific"].extend([
                        {
                            "question": q,
                            "domain": specialty,
                            "skill": skill,
                            "difficulty": difficulty_level,
                            "tip": self._get_question_tip(q, specialty)
                        }
                        for q in random.sample(questions, min(1, len(questions)))
                    ])
        
        # Add total and preparation tips
        questions_result["total_questions"] = (
            len(questions_result["behavioral"]) +
            len(questions_result["technical"]) +
            len(questions_result["domain_specific"])
        )
        questions_result["preparation_tips"] = self._get_preparation_tips(job_domain)
        
        return questions_result
    
    def _get_question_tip(self, question: str, category: str) -> str:
        """Get tips for answering a specific question"""
        tips = {
            "Leadership": "Use STAR method: Situation, Task, Action, Result",
            "Problem Solving": "Walk through your thought process step by step",
            "Teamwork": "Emphasize collaboration and communication",
            "System Design": "Start with requirements, then design high-level architecture",
            "Code Quality": "Discuss trade-offs and best practices",
        }
        
        return tips.get(category, "Think through your answer carefully before responding")
    
    def _get_preparation_tips(self, job_domain: str) -> List[str]:
        """Get interview preparation tips"""
        general_tips = [
            "Practice with a friend or mentor before the actual interview",
            "Research the company and its tech stack thoroughly",
            "Be ready to discuss your past projects and achievements in detail",
            "Ask insightful questions about the role and team",
            "Follow up after the interview with a thank you message",
        ]
        
        domain_tips = {
            "Data Science": [
                "Be prepared to discuss your machine learning models and metrics",
                "Practice SQL optimization and data manipulation",
                "Have a data visualization project ready to discuss",
            ],
            "Backend Development": [
                "Prepare to discuss system design and scalability",
                "Be ready to code a solution in your preferred language",
                "Understand database design and query optimization",
            ],
            "Frontend Development": [
                "Prepare a live coding interview (UI component or algorithm)",
                "Have responsive design examples ready",
                "Discuss performance optimization techniques",
            ]
        }
        
        return general_tips + domain_tips.get(job_domain, [])
