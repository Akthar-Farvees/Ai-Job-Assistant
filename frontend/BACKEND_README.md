# AI Job Application Assistant - Backend

Complete FastAPI backend with BERT, spaCy, and AI/ML capabilities.

## Directory Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── resume_routes.py
│   │   ├── job_routes.py
│   │   └── recommendation_routes.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── resume_parser.py
│   │   ├── skill_extractor.py
│   │   ├── job_classifier.py
│   │   ├── similarity_matcher.py
│   │   └── recommendation_engine.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   └── schemas.py
│   └── utils/
│       ├── __init__.py
│       └── config.py
├── uploads/  (created automatically)
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README_BACKEND.md (this file)
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

###4. Set Up Environment Variables

Create a `.env` file:

```env
# MongoDB
MONGODB_URI=mongodb+srv://your-username:your-password@cluster.mongodb.net/
DATABASE_NAME=job_assistant

# CORS
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# API Settings
API_V1_PREFIX=/api
DEBUG=True

# Model Settings
BERT_MODEL=bert-base-uncased
SENTENCE_TRANSFORMER_MODEL=sentence-transformers/all-MiniLM-L6-v2
SPACY_MODEL=en_core_web_sm

# Upload Settings
MAX_UPLOAD_SIZE=10485760  # 10MB
ALLOWED_EXTENSIONS=.pdf,.docx,.doc
```

### 5. MongoDB Setup

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register)
2. Create a free cluster
3. Create a database user
4. Whitelist your IP address
5. Get your connection string and add it to `.env`

### 6. Run the Server

```bash
# Development mode with auto-reload
uvicorn main:app --reload --port 8000

# Production mode
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

Documentation will be at `http://localhost:8000/docs`

## API Endpoints

### Resume Management
- `POST /api/resume/upload` - Upload and parse resume file
- `POST /api/resume/analyze` - Analyze resume structure and extract skills
- `GET /api/resume/{resume_id}` - Get resume details

### Job Analysis
- `POST /api/job/analyze` - Classify job description and extract requirements
- `POST /api/job/match` - Match resume against job description

### Recommendations
- `POST /api/recommendations/skills` - Get skill gap recommendations
- `POST /api/recommendations/interview` - Generate interview questions
- `POST /api/recommendations/improve` - Get resume improvement suggestions

## AI/ML Models Used

### 1. BERT (Transformers)
- Model: `bert-base-uncased`
- Purpose: Job description classification, semantic understanding
- First run will download ~500MB

### 2. Sentence Transformers
- Model: `sentence-transformers/all-MiniLM-L6-v2`
- Purpose: Semantic similarity matching between resume and jobs
- First run will download ~90MB

### 3. spaCy
- Model: `en_core_web_sm`
- Purpose: Named Entity Recognition for skill extraction
- Size: ~12MB

## Key Features

1. **Resume Parsing**: Extracts text from PDF/DOCX files
2. **Section Detection**: Identifies resume sections (education, experience, skills)
3. **Skill Extraction**: Uses NER to detect technical and soft skills
4. **Job Classification**: BERT-based classification of job level and domain
5. **Semantic Matching**: Similarity scoring using embeddings
6. **Recommendations**: AI-generated suggestions for improvement

## Development Notes

- Models are cached after first download
- Upload folder is created automatically
- MongoDB connection is async using Motor
- CORS is configured for Next.js frontend
- File uploads are limited to 10MB

## Testing

```bash
# Run with pytest (install pytest first)
pytest tests/

# Test individual endpoints
curl -X POST "http://localhost:8000/api/resume/upload" -F "file=@sample_resume.pdf"
```

## Deployment

### Docker
```bash
docker build -t job-assistant-backend .
docker run -p 8000:8000 --env-file .env job-assistant-backend
```

### Cloud Platforms
- Railway
- Render
- Heroku
- AWS/GCP/Azure

## Troubleshooting

**Issue**: Models not downloading
- **Solution**: Check internet connection, run with `--no-cache-dir` flag

**Issue**: MongoDB connection failed
- **Solution**: Check connection string, whitelist IP, verify credentials

**Issue**: File upload fails
- **Solution**: Check file size (<10MB), ensure uploads directory exists

**Issue**: Out of memory
- **Solution**: Reduce batch size, use smaller BERT model, increase system RAM

## License
MIT - Academic Project
