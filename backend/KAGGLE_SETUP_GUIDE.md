# Kaggle Datasets & SQLite Setup Guide

## Overview
This guide explains how to:
1. Download real-world datasets from Kaggle
2. Convert the project from MongoDB to SQLite
3. Process and load datasets into the database
4. Use NLP models with the datasets

---

## Part 1: Setting Up Kaggle API

### Step 1.1: Install Kaggle Package
```bash
pip install kaggle
```

### Step 1.2: Get Kaggle API Credentials
1. Go to https://www.kaggle.com/settings/account
2. Scroll to "API" section
3. Click "Create New Token" - downloads `kaggle.json`
4. Place the file in your home directory:
   - **Windows**: `C:\Users\<YourUsername>\.kaggle\kaggle.json`
   - **Mac/Linux**: `~/.kaggle/kaggle.json`

### Step 1.3: Set Proper Permissions
```bash
# Mac/Linux only
chmod 600 ~/.kaggle/kaggle.json

# Windows - already protected by default
```

---

## Part 2: Recommended Kaggle Datasets

### Job Postings Datasets

#### 1. **Google Jobs Dataset**
- **Dataset ID**: `jamessyno/job-postings-from-google-fiona`
- **Size**: ~2K jobs
- **Features**: Title, Company, Description, Location, Salary
```bash
kaggle datasets download -d jamessyno/job-postings-from-google-fiona
```

#### 2. **LinkedIn Jobs Dataset**
- **Dataset ID**: `datadazing/job-postings-from-linkedin`
- **Size**: ~50K+ jobs
- **Features**: Job Title, Company, Skills Required, Salary
```bash
kaggle datasets download -d datadazing/job-postings-from-linkedin
```

#### 3. **LinkedIn Jobs Dataset 2**
- **Dataset ID**: `andrewmvd/linkedin-jobs-dataset`
- **Size**: ~33K jobs
- **Features**: Comprehensive job details
```bash
kaggle datasets download -d andrewmvd/linkedin-jobs-dataset
```

### Skills & Resume Datasets

#### 4. **Skills Classification Dataset**
- **Dataset ID**: `ashiqprabhu/skills-data-for-resume`
- **Size**: ~15K records
- **Features**: Skills, Categories, Experience Level
```bash
kaggle datasets download -d ashiqprabhu/skills-data-for-resume
```

#### 5. **Resume Dataset**
- **Dataset ID**: `snehaanbhawal/resume-dataset`
- **Size**: ~2.2K resumes
- **Features**: Resume text, skills extracted
```bash
kaggle datasets download -d snehaanbhawal/resume-dataset
```

---

## Part 3: Project Structure Changes (MongoDB → SQLite)

### Before (MongoDB)
```
backend/
├── app/
│   └── models/
│       └── database.py (MongoDB connection)
```

### After (SQLite)
```
backend/
├── app/
│   └── models/
│       ├── database.py (legacy - kept for reference)
│       └── database_sqlite.py (NEW - SQLite setup)
├── scripts/
│   ├── kaggle_loader.py (NEW - Download datasets)
│   ├── init_db.py (NEW - Initialize DB)
│   └── process_datasets.py (NEW - Data preprocessing)
└── datasets/
    ├── google-jobs/ (Downloaded datasets)
    ├── linkedin-jobs/
    └── processed_jobs.json (Processed data)
```

---

## Part 4: Setting Up SQLite

### Step 4.1: Update Configuration

Create/Update `.env` file in `backend/`:
```env
# Database Type
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///./job_assistant.db

# Kaggle Configuration
KAGGLE_USERNAME=your_kaggle_username
KAGGLE_KEY=your_kaggle_api_key

# ML Models
BERT_MODEL=bert-base-uncased
SENTENCE_TRANSFORMER_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Step 4.2: Update Dependencies

Your `requirements.txt` should now include:
```
sqlalchemy==2.0.23
kaggle==1.5.13
pandas==2.2.0
numpy==1.26.3
```

**Install updated requirements:**
```bash
pip install -r requirements.txt
```

### Step 4.3: Initialize Database

Run the initialization script:
```bash
cd backend
python scripts/init_db.py
```

**Output:**
```
============================================================
Database Initialization Script
============================================================
✓ Database tables created
Loading Kaggle datasets...
Downloading jamessyno/job-postings-from-google-fiona...
✓ Downloaded to datasets/job-postings-from-google-fiona
Storing 2000 job postings...
✓ Stored 2000 jobs in database
✓ Loaded 5 interview questions
============================================================
✓ Database initialized successfully with datasets!
============================================================
```

---

## Part 5: Database Tables Created

### Table 1: `resumes`
Stores uploaded resumes and analysis results
```
- id (Primary Key)
- user_id
- filename
- text_content
- skills (JSON)
- sections (JSON)
- missing_sections (JSON)
- ats_score (float)
- created_at, updated_at
```

### Table 2: `jobs`
Stores job postings from Kaggle
```
- id (Primary Key)
- title
- description
- company
- required_skills (JSON)
- key_requirements (JSON)
- job_level (entry, junior, senior, lead)
- job_domain (tech, finance, data, etc)
- salary_range
- source (kaggle, manual)
- created_at
```

### Table 3: `match_results`
Resume-Job matching results
```
- id (Primary Key)
- resume_id
- job_id
- match_score (0-1)
- matching_skills (JSON)
- missing_skills (JSON)
- created_at
```

### Table 4: `skill_recommendations`
Recommended skills to improve
```
- id (Primary Key)
- resume_id
- skill
- priority (high, medium, low)
- resources (JSON)
- category
- estimated_hours
- created_at
```

### Table 5: `interview_questions`
Training interview questions
```
- id (Primary Key)
- question
- category (behavioral, technical)
- difficulty (easy, medium, hard)
- suggested_answer
- skills_tested (JSON)
- created_at
```

### Table 6: `training_datasets`
Track imported datasets
```
- id (Primary Key)
- dataset_name
- source (kaggle, manual)
- total_records
- last_updated
- status (active, archived)
```

---

## Part 6: Download Datasets Manually

If Kaggle API doesn't work, download manually:

```bash
# Create datasets directory
mkdir backend/datasets
cd backend/datasets

# Download and extract manually from:
# https://www.kaggle.com/jamessyno/job-postings-from-google-fiona
# https://www.kaggle.com/datadazing/job-postings-from-linkedin
# https://www.kaggle.com/andrewmvd/linkedin-jobs-dataset

# Then run initialization
cd ..
python scripts/init_db.py
```

---

## Part 7: Using the System

### 7.1: Start the Backend
```bash
cd backend
uvicorn main:app --reload
```

### 7.2: Upload a Resume
```bash
curl -X POST "http://localhost:8000/api/resume/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@path/to/resume.pdf"
```

### 7.3: Analyze Resume
```bash
curl "http://localhost:8000/api/resume/analyze/{resume_id}"
```

### 7.4: Get Job Recommendations
```bash
curl "http://localhost:8000/api/jobs/match/{resume_id}"
```

### 7.5: Get Skill Recommendations
```bash
curl "http://localhost:8000/api/recommendations/skills/{resume_id}"
```

---

## Part 8: Database Queries

### View Jobs in SQLite
```bash
# Using sqlite3 CLI
sqlite3 backend/job_assistant.db

# Inside sqlite3:
> SELECT COUNT(*) FROM jobs;
> SELECT title, company FROM jobs LIMIT 10;
> SELECT DISTINCT job_level FROM jobs;
```

### Query with Python
```python
from app.models.database_sqlite import SessionLocal, Job

db = SessionLocal()
jobs = db.query(Job).filter(Job.job_level == "senior").all()
print(f"Found {len(jobs)} senior positions")

db.close()
```

---

## Part 9: Dataset Statistics

After loading all recommended datasets, you'll have:

| Dataset | Records | Size | Focus |
|---------|---------|------|-------|
| Google Jobs | ~2,000 | 50MB | Large tech companies |
| LinkedIn Jobs | ~50,000+ | 200MB | Diverse companies |
| LinkedIn Jobs 2 | ~33,000 | 150MB | Comprehensive data |
| Skills Dataset | ~15,000 | 50MB | Skill classification |
| Interview Questions | 1,000+ | 10MB | Q&A pairs |
| **TOTAL** | **~100K+** | **~460MB** | All job market data |

---

## Part 10: NLP Model Integration

The system uses these NLP models:

### 1. **BERT** (for skill extraction)
```python
from transformers import AutoTokenizer, AutoModelForTokenClassification
model_name = "bert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForTokenClassification.from_pretrained(model_name)
```

### 2. **Sentence Transformers** (for similarity matching)
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(["Python", "JavaScript"])
```

### 3. **spaCy** (for NER and text processing)
```python
import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp("John Smith works at Google")
```

---

## Part 11: Troubleshooting

### Issue: Kaggle API not working
```bash
# Solution: Check credentials
cat ~/.kaggle/kaggle.json  # Should have username and key

# Verify file permissions
ls -la ~/.kaggle/kaggle.json  # Should be 600
```

### Issue: Database locked error
```bash
# Solution: Delete old database and reinitialize
rm backend/job_assistant.db
python scripts/init_db.py
```

### Issue: Out of memory with large datasets
```bash
# Solution: Process datasets in chunks
# Edit kaggle_loader.py - chunk_size=5000
for chunk in pd.read_csv(file, chunksize=5000):
    process_chunk(chunk)
```

### Issue: Missing NLP models
```bash
# Download models
python -m spacy download en_core_web_sm

# Or install with:
pip install -U spacy-lookups-data
```

---

## Part 12: Performance Optimization

### Add Database Indexes
```python
# In database_sqlite.py
from sqlalchemy import Index

Index('idx_jobs_level', Job.job_level)
Index('idx_jobs_domain', Job.job_domain)
Index('idx_jobs_title', Job.title)
```

### Enable Query Caching
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_top_skills(domain: str):
    db = SessionLocal()
    # ... query logic
    return results
```

### Batch Processing
```python
# Load large datasets in batches
batch_size = 1000
for i in range(0, len(jobs), batch_size):
    batch = jobs[i:i+batch_size]
    db.bulk_insert_mappings(Job, batch)
    db.commit()
```

---

## Summary

✅ **What you've done:**
- Converted from MongoDB to SQLite
- Integrated Kaggle datasets
- Set up NLP model pipeline
- Created database initialization scripts

✅ **Next Steps:**
1. Install Kaggle API
2. Download datasets
3. Run `python scripts/init_db.py`
4. Start the backend server
5. Test with frontend

✅ **Dataset Coverage:**
- 100,000+ job postings
- Skills classification
- Interview Q&A
- Resume templates

Enjoy your AI-powered resume and job application system! 🚀
