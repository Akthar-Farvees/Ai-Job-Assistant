"""
Database Initialization Script
Initializes SQLite database and loads Kaggle datasets
"""

import os
import sys
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.models.database_sqlite import init_db, SessionLocal, Resume, Job, InterviewQuestion, TrainingDataset
from app.services.skill_extractor import SkillExtractor
from scripts.kaggle_loader import KaggleDatasetLoader
from app.utils.config import settings

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DatabaseInitializer:
    """Initialize database with Kaggle datasets"""
    
    def __init__(self):
        self.db = SessionLocal()
        self.skill_extractor = SkillExtractor()
        self.loader = KaggleDatasetLoader(settings.datasets_dir)
    
    def initialize_database(self):
        """Create all tables"""
        try:
            init_db()
            logger.info("✓ Database tables created")
        except Exception as e:
            logger.error(f"✗ Failed to create tables: {str(e)}")
            raise
    
    def load_kaggle_datasets(self):
        """Load Kaggle job datasets into database"""
        logger.info("Loading Kaggle datasets...")
        
        # Load job postings
        job_df = self.loader.load_job_postings_dataset()
        
        if job_df.empty:
            logger.warning("No job datasets found. Please download Kaggle datasets manually.")
            logger.info("\nTo download datasets:")
            logger.info("1. Install: pip install kaggle")
            logger.info("2. Get API key from https://www.kaggle.com/settings/account")
            logger.info("3. Place in ~/.kaggle/kaggle.json")
            logger.info("4. Run this script again")
            return False
        
        # Process and store jobs
        processed_jobs = self.loader.process_job_dataset(job_df)
        self.store_jobs(processed_jobs)
        
        return True
    
    def store_jobs(self, jobs: List[Dict]):
        """Store processed jobs in database"""
        logger.info(f"Storing {len(jobs)} job postings...")
        
        try:
            for job_data in jobs:
                # Extract skills from job description
                description = job_data['description']
                skills = self.skill_extractor.extract_skills(description)
                
                job = Job(
                    id=job_data['id'],
                    title=job_data['title'],
                    description=description,
                    company=job_data['company'],
                    required_skills=json.dumps(skills),
                    key_requirements=json.dumps(self._extract_requirements(description)),
                    job_level=self._detect_job_level(job_data['title']),
                    job_domain=self._detect_domain(description),
                    source="kaggle"
                )
                
                # Check if job already exists
                existing = self.db.query(Job).filter(Job.id == job.id).first()
                if not existing:
                    self.db.add(job)
            
            self.db.commit()
            logger.info(f"✓ Stored {len(jobs)} jobs in database")
            
            # Track dataset
            dataset = TrainingDataset(
                id="kaggle_jobs_" + datetime.utcnow().isoformat(),
                dataset_name="kaggle_jobs",
                source="kaggle",
                total_records=len(jobs),
                status="active"
            )
            self.db.add(dataset)
            self.db.commit()
        
        except Exception as e:
            self.db.rollback()
            logger.error(f"✗ Failed to store jobs: {str(e)}")
            raise
    
    def load_sample_interview_questions(self):
        """Load sample interview questions"""
        logger.info("Loading interview questions...")
        
        questions = [
            {
                "question": "Tell me about your experience with Python",
                "category": "technical",
                "difficulty": "easy",
                "skills": ["python"]
            },
            {
                "question": "Describe a challenging project you worked on",
                "category": "behavioral",
                "difficulty": "medium",
                "skills": ["problem-solving"]
            },
            {
                "question": "How would you design a scalable web application?",
                "category": "technical",
                "difficulty": "hard",
                "skills": ["system-design", "scalability"]
            },
            {
                "question": "Tell me about a time you failed and what you learned",
                "category": "behavioral",
                "difficulty": "medium",
                "skills": ["learning", "resilience"]
            },
            {
                "question": "Explain your understanding of databases and SQL",
                "category": "technical",
                "difficulty": "medium",
                "skills": ["sql", "databases"]
            }
        ]
        
        try:
            for q in questions:
                question = InterviewQuestion(
                    id=f"iq_{hash(q['question']) % 10000}",
                    question=q["question"],
                    category=q["category"],
                    difficulty=q["difficulty"],
                    skills_tested=json.dumps(q["skills"])
                )
                
                existing = self.db.query(InterviewQuestion).filter(
                    InterviewQuestion.question == question.question
                ).first()
                
                if not existing:
                    self.db.add(question)
            
            self.db.commit()
            logger.info(f"✓ Loaded {len(questions)} interview questions")
        
        except Exception as e:
            self.db.rollback()
            logger.error(f"✗ Failed to load questions: {str(e)}")
    
    @staticmethod
    def _extract_requirements(text: str) -> List[str]:
        """Extract key requirements from text"""
        keywords = [
            "experience", "required", "must have", "mandatory",
            "years", "knowledge", "proficiency", "expertise"
        ]
        
        requirements = []
        sentences = text.split('.')
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            if any(keyword in sentence_lower for keyword in keywords):
                req = sentence.strip()
                if req and len(req) > 10:
                    requirements.append(req)
        
        return requirements[:5]  # Top 5 requirements
    
    @staticmethod
    def _detect_job_level(title: str) -> str:
        """Detect job level from title"""
        title_lower = title.lower()
        
        if any(word in title_lower for word in ["senior", "lead", "principal", "manager", "director"]):
            return "senior"
        elif any(word in title_lower for word in ["junior", "entry", "graduate", "intern"]):
            return "entry"
        else:
            return "junior"
    
    @staticmethod
    def _detect_domain(text: str) -> str:
        """Detect job domain from description"""
        text_lower = text.lower()
        
        domains = {
            "backend": ["backend", "server", "api", "database"],
            "frontend": ["frontend", "ui", "web", "react", "angular"],
            "fullstack": ["full stack", "fullstack"],
            "data": ["data", "analytics", "ml", "ai", "machine learning"],
            "devops": ["devops", "cloud", "aws", "azure", "kubernetes"],
            "finance": ["finance", "banking", "trading", "fintech"],
        }
        
        for domain, keywords in domains.items():
            if any(keyword in text_lower for keyword in keywords):
                return domain
        
        return "general"
    
    def close(self):
        """Close database connection"""
        self.db.close()


def main():
    """Main initialization function"""
    logger.info("=" * 60)
    logger.info("Database Initialization Script")
    logger.info("=" * 60)
    
    initializer = DatabaseInitializer()
    
    try:
        # Step 1: Initialize database tables
        initializer.initialize_database()
        
        # Step 2: Load Kaggle datasets (optional)
        has_data = initializer.load_kaggle_datasets()
        
        # Step 3: Load sample interview questions
        initializer.load_sample_interview_questions()
        
        logger.info("\n" + "=" * 60)
        if has_data:
            logger.info("✓ Database initialized successfully with datasets!")
        else:
            logger.info("✓ Database initialized (without Kaggle datasets)")
            logger.info("\nTo add Kaggle datasets later:")
            logger.info("  python scripts/init_db.py --download-kaggle")
        logger.info("=" * 60)
    
    finally:
        initializer.close()


if __name__ == "__main__":
    main()
