# Complete Setup Instructions - Kaggle Integration & SQLite

## Quick Start (10 Minutes)

### Step 1: Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Configure Kaggle (Optional)
```bash
# Get API key from https://www.kaggle.com/settings/account
# Place kaggle.json in ~/.kaggle/

# Verify:
kaggle datasets list
```

### Step 3: Initialize Database
```bash
# Creates SQLite database and loads sample data
python scripts/init_db.py
```

### Step 4: Start Backend
```bash
uvicorn main:app --reload
# Server runs on http://localhost:8000
```

### Step 5: Start Frontend (New Terminal)
```bash
cd ../frontend
npm install
npm run dev
# Open http://localhost:3000
```

## Detailed Configuration

### Environment Variables (.env)

Create `backend/.env`:
```env
# Database
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///./job_assistant.db

# Kaggle (Optional - for downloading datasets)
KAGGLE_USERNAME=your_username
KAGGLE_KEY=your_api_key

# API Settings
CORS_ORIGINS=http://localhost:3000

# ML Models (Optional - defaults shown)
BERT_MODEL=bert-base-uncased
SENTENCE_TRANSFORMER_MODEL=sentence-transformers/all-MiniLM-L6-v2
SPACY_MODEL=en_core_web_sm

# Upload limits
MAX_UPLOAD_SIZE=10485760  # 10MB
```

## Dataset Download Options

### Option A: Automated Download (Recommended)
```bash
# If Kaggle API is configured:
python scripts/init_db.py

# Automatically downloads:
# - Google Jobs (~2K)
# - LinkedIn Jobs (~50K+)
# - Skills Dataset (~15K)
# - Interview Questions
```

### Option B: Manual Download
1. Visit https://www.kaggle.com/
2. Search for each dataset:
   - `jamessyno/job-postings-from-google-fiona`
   - `datadazing/job-postings-from-linkedin`
   - `andrewmvd/linkedin-jobs-dataset`
3. Click "Download"
4. Extract to `backend/datasets/`
5. Run: `python scripts/init_db.py`

### Option C: Use Provided Sample Data
```bash
# Creates database with sample data (~100 jobs)
python scripts/init_db.py

# (No datasets needed - uses embedded samples)
```

## Database Structure

### SQLite Database File
```
backend/job_assistant.db
```

### Tables Created

**1. resumes**
- Upload user resumes
- Store analysis results (skills, sections, scores)

**2. jobs**
- Store job postings from Kaggle/manual sources
- Store extracted skills, requirements, level, domain

**3. match_results**
- Store resume-job matching results
- Store skill gap analysis

**4. skill_recommendations**
- Store personalized skill recommendations
- Priority levels & learning resources

**5. interview_questions**
- Store practice interview questions
- Categorized by topic and difficulty

**6. training_datasets**
- Track imported datasets
- Manage dataset versions

## API Endpoints

### Resume Endpoints
```
POST   /api/resume/upload              - Upload resume
GET    /api/resume/{resume_id}         - Get resume details
GET    /api/resume/analyze/{resume_id} - Analyze resume
DELETE /api/resume/{resume_id}         - Delete resume
```

### Job Endpoints
```
GET    /api/jobs/all                   - List all jobs
GET    /api/jobs/{job_id}              - Get job details
POST   /api/jobs/search                - Search jobs
GET    /api/jobs/match/{resume_id}     - Match resume to jobs
```

### Recommendation Endpoints
```
GET    /api/recommendations/skills/{resume_id}         - Skill recommendations
GET    /api/recommendations/interview/{resume_id}      - Interview questions
GET    /api/recommendations/improvements/{resume_id}   - Resume improvements
```

### Analysis Endpoints
```
POST   /api/analysis/job-classification    - Classify job description
POST   /api/analysis/skill-gap              - Analyze skill gaps
POST   /api/analysis/ats-score              - Calculate ATS score
```

Then edit `.env` and add your MongoDB connection string:
```env
MONGODB_URI=mongodb+srv://your-username:your-password@cluster.mongodb.net/
DATABASE_NAME=job_assistant
CORS_ORIGINS=http://localhost:3000
```

### Step 6: Run the Backend Server
```bash
uvicorn main:app --reload --port 8000
```

---

## 🎯 Quick Reference

### Backend (Python/FastAPI):
```bash
cd backend
venv\Scripts\activate      # Activate virtual environment
uvicorn main:app --reload  # Run server on port 8000
```

### Frontend (Node.js/Next.js):
```bash
cd frontend
npm run dev                # Run server on port 3000
```

---

## ⚠️ Common Mistakes

❌ **WRONG:** `npm run dev` in backend (backend is Python, not Node!)
✅ **RIGHT:** `uvicorn main:app --reload` in backend

❌ **WRONG:** `python main.py` (won't work without uvicorn)
✅ **RIGHT:** `uvicorn main:app --reload`

❌ **WRONG:** Running without virtual environment
✅ **RIGHT:** Always activate venv first

---

## 🔍 Verify Setup

After starting both servers:
- ✅ Frontend: http://localhost:3000
- ✅ Backend API docs: http://localhost:8000/docs
- ✅ Backend health: http://localhost:8000/health

---

## 📝 MongoDB Setup (Required!)

Before running the backend, you MUST:

1. Go to https://www.mongodb.com/cloud/atlas/register
2. Create free cluster (M0 Basic)
3. Create database user with password
4. Go to "Network Access" → Add IP `0.0.0.0/0`
5. Get connection string from "Connect" → "Connect your application"
6. Add to `.env` file

Example connection string:
```
mongodb+srv://myuser:mypassword@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
```
