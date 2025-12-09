# Backend Files - Complete Python Code

Since the backend folder is outside the accessible workspace, I'm providing all backend files here as referenced code that you'll need to create manually.

## File Structure

Create the following directory structure in the parent `MP` folder:

```
MP/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── resume_routes.py
│   │   │   ├── job_routes.py
│   │   │   └── recommendation_routes.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── resume_parser.py
│   │   │   ├── skill_extractor.py
│   │   │   ├── job_classifier.py
│   │   │   ├── similarity_matcher.py
│   │   │   └── recommendation_engine.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── database.py
│   │   │   └── schemas.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── config.py
│   ├── uploads/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── .gitignore
│   └── Dockerfile
```

## Step 1: Navigate and Create Backend Folder

```bash
cd "c:\Users\junai\OneDrive\Desktop\OUSL\EEX6340 EEX7340 - AI Agent\Mini Project\MP"
mkdir backend
cd backend
```

## Step 2: Create requirements.txt

Copy the following into `backend/requirements.txt`:

```
# FastAPI Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-multipart==0.0.6

# Database
motor==3.3.2
pymongo==4.6.1

# AI/ML Libraries
transformers==4.37.2
sentence-transformers==2.3.1
torch==2.1.2
spacy==3.7.2
scikit-learn==1.4.0

# File Processing
PyPDF2==3.0.1
python-docx==1.1.0
pdfplumber==0.10.3

# Data Processing
pandas==2.2.0
numpy==1.26.3

# Validation & Environment
pydantic==2.5.3
pydantic-settings==2.1.0
python-dotenv==1.0.0

# CORS & Security
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# Utilities
aiofiles==23.2.1
```

## Step 3: Create .env.example

```env
# MongoDB
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
DATABASE_NAME=job_assistant

# CORS  
CORS_ORIGINS=http://localhost:3000

# Models
BERT_MODEL=bert-base-uncased
SENTENCE_TRANSFORMER_MODEL=sentence-transformers/all-MiniLM-L6-v2
SPACY_MODEL=en_core_web_sm

# Upload
MAX_UPLOAD_SIZE=10485760
ALLOWED_EXTENSIONS=.pdf,.docx,.doc
```

## Step 4: Create .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# Models & Data
*.pth
*.bin
models/
uploads/*
!uploads/.gitkeep

# Environment
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

## Step 5: Backend Code Files

I'll create a downloadable artifact with all the Python code for the backend. Please check the artifacts section for:

1. `backend_complete_code.md` - Contains all Python files with full implementation

This includes:
- `main.py` - FastAPI application entry point
- All route files (resume_routes.py, job_routes.py, recommendation_routes.py)
- All service files (parsers, extractors, AI models)
- Database models and schemas
- Configuration utilities

## Step 6: Installation Steps

After creating all files:

```bash
# Create virtual environment
python -m venv venv

# Activate
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Create .env from .env.example and fill in your MongoDB URI

# Run server
uvicorn main:app --reload --port 8000
```

## Important Notes

1. **MongoDB Atlas**: You need to create a free cluster at mongodb.com
2. **Models**: First run will download BERT and Sentence Transformers (~600MB total)
3. **RAM**: Ensure you have at least 4GB RAM available for models
4. **Python Version**: Use Python 3.9 or higher

## Next Steps

Please review the `BACKEND_README.md` file in the frontend folder for complete setup instructions. I'll now create the complete backend code artifact.
