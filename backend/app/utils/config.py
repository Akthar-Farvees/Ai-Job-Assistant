import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database Configuration
    # Choose: "sqlite" or "mongodb"
    database_type: str = os.getenv("DATABASE_TYPE", "sqlite")
    
    # SQLite Configuration
    sqlite_url: str = os.getenv("DATABASE_URL", "sqlite:///./job_assistant.db")
    
    # MongoDB Configuration (legacy)
    mongodb_uri: str = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    database_name: str = os.getenv("DATABASE_NAME", "job_assistant")
    
    # NLP Models
    bert_model: str = os.getenv("BERT_MODEL", "bert-base-uncased")
    sentence_transformer_model: str = os.getenv(
        "SENTENCE_TRANSFORMER_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )
    spacy_model: str = os.getenv("SPACY_MODEL", "en_core_web_sm")
    
    # Kaggle Configuration
    kaggle_username: Optional[str] = os.getenv("KAGGLE_USERNAME")
    kaggle_key: Optional[str] = os.getenv("KAGGLE_KEY")
    kaggle_datasets: list = [
        "jamessyno/job-postings-from-google-fiona",
        "datadazing/job-postings-from-linkedin",
        "andrewmvd/linkedin-jobs-dataset"
    ]
    
    # Upload settings
    max_upload_size: int = 10485760  # 10MB
    allowed_extensions: list = [".pdf", ".docx", ".doc"]
    upload_dir: str = "uploads"
    datasets_dir: str = "datasets"
    
    # CORS
    cors_origins: str = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    
    # ML/AI Settings
    min_skill_match_threshold: float = 0.6
    min_similarity_threshold: float = 0.5
    max_recommendations: int = 5
    interview_questions_per_category: int = 3
    
    class Config:
        case_sensitive = False
        env_file = ".env"

settings = Settings()
