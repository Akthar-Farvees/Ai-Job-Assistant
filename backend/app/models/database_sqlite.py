"""
SQLite Database Configuration using SQLAlchemy
Replaces MongoDB with SQLite for easier local development and Kaggle dataset integration
"""

from sqlalchemy import create_engine, Column, String, Float, DateTime, Text, Integer, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime
import os

# Database URL - SQLite
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./job_assistant.db")

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
    echo=False  # Set to True for SQL debugging
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

# SQLAlchemy Models
class Resume(Base):
    """Resume records"""
    __tablename__ = "resumes"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True)
    filename = Column(String)
    text_content = Column(Text)
    skills = Column(String)  # JSON string
    sections = Column(String)  # JSON string
    missing_sections = Column(String)  # JSON string
    ats_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Job(Base):
    """Job descriptions for training and matching"""
    __tablename__ = "jobs"
    
    id = Column(String, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    company = Column(String, index=True)
    required_skills = Column(String)  # JSON string
    key_requirements = Column(String)  # JSON string
    job_level = Column(String)  # entry, junior, senior, lead
    job_domain = Column(String)  # tech, finance, etc
    salary_range = Column(String)
    source = Column(String)  # kaggle, manual, etc
    created_at = Column(DateTime, default=datetime.utcnow)


class MatchResult(Base):
    """Resume-Job matching results"""
    __tablename__ = "match_results"
    
    id = Column(String, primary_key=True, index=True)
    resume_id = Column(String, index=True)
    job_id = Column(String, index=True)
    match_score = Column(Float)
    matching_skills = Column(String)  # JSON string
    missing_skills = Column(String)  # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)


class SkillRecommendation(Base):
    """Skill recommendations for users"""
    __tablename__ = "skill_recommendations"
    
    id = Column(String, primary_key=True, index=True)
    resume_id = Column(String, index=True)
    skill = Column(String)
    priority = Column(String)  # high, medium, low
    resources = Column(String)  # JSON string
    category = Column(String)
    estimated_hours = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)


class InterviewQuestion(Base):
    """Interview preparation questions"""
    __tablename__ = "interview_questions"
    
    id = Column(String, primary_key=True, index=True)
    question = Column(Text)
    category = Column(String)  # behavioral, technical, etc
    difficulty = Column(String)  # easy, medium, hard
    suggested_answer = Column(Text)
    skills_tested = Column(String)  # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)


class TrainingDataset(Base):
    """Track imported Kaggle datasets"""
    __tablename__ = "training_datasets"
    
    id = Column(String, primary_key=True, index=True)
    dataset_name = Column(String, unique=True)
    source = Column(String)  # kaggle dataset name
    total_records = Column(Integer)
    last_updated = Column(DateTime, default=datetime.utcnow)
    status = Column(String)  # active, archived


def init_db():
    """Initialize database - create all tables"""
    Base.metadata.create_all(bind=engine)
    print("✓ Database initialized successfully")


def drop_db():
    """Drop all tables - USE WITH CAUTION"""
    Base.metadata.drop_all(bind=engine)
    print("✓ Database dropped")


def get_db() -> Session:
    """Get database session dependency"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Dependency for FastAPI routes
async def get_db_async():
    """Async database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
