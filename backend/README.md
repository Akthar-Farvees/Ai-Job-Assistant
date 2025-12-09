# AI Job Application Assistant - Backend

Complete Python backend for AI-powered resume analysis and job matching.

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm
```

### 2. Configure Environment

Copy `.env.example` to `.env` and update with your MongoDB connection string:

```env
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
DATABASE_NAME=job_assistant
CORS_ORIGINS=http://localhost:3000
```

### 3. Run Server

```bash
uvicorn main:app --reload --port 8000
```

API will be available at: **http://localhost:8000**
Interactive docs at: **http://localhost:8000/docs**

## 📡 API Endpoints

### Resume Endpoints
- `POST /api/resume/upload` - Upload resume (PDF/DOCX)
- `POST /api/resume/analyze` - Analyze resume structure
- `GET /api/resume/{id}` - Get resume details

### Job Endpoints
- `POST /api/job/analyze` - Analyze job description
- `POST /api/job/match` - Match resume to job

### Recommendation Endpoints
- `POST /api/recommendations/skills` - Get skill recommendations
- `POST /api/recommendations/interview` - Generate interview questions
- `POST /api/recommendations/improve` - Get resume improvements

## 🤖 AI/ML Models

### BERT (bert-base-uncased)
- Job classification
- Domain detection
- Zero-shot text classification

### Sentence Transformers (all-MiniLM-L6-v2)
- Semantic similarity matching
- Resume-job compatibility scoring

### spaCy (en_core_web_sm)
- Named Entity Recognition
- Skill extraction
- Text processing

## 📁 Project Structure

```
backend/
├── app/
│   ├── routes/          # API endpoints
│   ├── services/        # AI/ML services
│   ├── models/          # Database & schemas
│   └── utils/           # Configuration
├── uploads/             # Temporary file storage
├── main.py              # FastAPI application
└── requirements.txt     # Dependencies
```

## 🐳 Docker Deployment

```bash
# Build image
docker build -t job-assistant-backend .

# Run container
docker run -p 8000:8000 --env-file .env job-assistant-backend
```

## 🔧 Development

### Testing API

Use the interactive Swagger docs at `/docs` or:

```bash
# Health check
curl http://localhost:8000/health

# Upload resume
curl -X POST -F "file=@resume.pdf" http://localhost:8000/api/resume/upload
```

### Adding New Features

1. Create service in `app/services/`
2. Add route in `app/routes/`
3. Update schemas in `app/models/schemas.py`
4. Register router in `main.py`

## 📝 Requirements

- Python 3.10+
- MongoDB (Atlas or local)
- 2GB+ RAM (for AI models)
- ~1GB disk space (models + dependencies)

## ⚠️ Troubleshooting

**MongoDB Connection Error:**
- Check connection string in `.env`
- Whitelist IP address in MongoDB Atlas
- Verify network access

**Model Download Issues:**
- Ensure stable internet connection
- Models download on first use (~600MB total)
- Check disk space availability

**Import Errors:**
- Activate virtual environment
- Run `pip install -r requirements.txt`
- Verify Python version (3.10+)

## 📚 Documentation

Full API documentation available at `/docs` when server is running.

## 🎓 For Reference

This backend implements:
- RESTful API design
- Async database operations
- AI/ML model integration
- File upload handling
- Error handling & validation
- CORS configuration
- Docker containerization

Perfect for academic mini projects demonstrating modern Python backend development with AI/ML integration!
