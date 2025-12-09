# AI Job Application Assistant

A production-ready AI-powered system that helps students prepare better resumes and job applications using NLP and machine learning.

## 🚀 Features

- **Resume Analysis**: Upload PDF/DOCX resumes and get AI-powered analysis
- **Skill Extraction**: Automatically detect technical and soft skills using spaCy NER
- **Job Matching**: Classify job descriptions and match against your resume using BERT
- **Gap Analysis**: Identify missing skills and resume sections
- **Interview Prep**: Get AI-generated practice interview questions
- **Recommendations**: Receive actionable suggestions to improve your resume

## 🛠️ Technology Stack

### Frontend
- Next.js 14 (App Router) with TypeScript
- Tailwind CSS + shadcn/ui components
- Recharts for data visualization
- React Dropzone for file uploads

### Backend
- FastAPI (Python)
- BERT (Hugging Face Transformers)
- spaCy for NER
- Sentence Transformers for semantic matching
- PyPDF2 & python-docx for file parsing

### Database
- MongoDB (Motor async driver)

## 📋 Prerequisites

- Node.js 18+ 
- Python 3.9+
- MongoDB Atlas account (free tier)
- 4GB+ RAM (for BERT models)

## 🔧 Setup Instructions

### Backend Setup

1. **Create backend folder** (in the parent MP directory):
```bash
# Navigate to the MP folder (parent of frontend)
cd "c:\Users\junai\OneDrive\Desktop\OUSL\EEX6340 EEX7340 - AI Agent\Mini Project\MP"

# Create backend directory
mkdir backend
cd backend
```

2. **Create Python virtual environment**:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
```

3. **Install dependencies**:
I'll provide the requirements.txt file - save it in the backend folder and run:
```bash
pip install -r requirements.txt
```

4. **Download spaCy model**:
```bash
python -m spacy download en_core_web_sm
```

5. **Set up environment variables**:
Create `.env` file in backend folder:
```env
MONGODB_URI=mongodb+srv://your-username:your-password@cluster.mongodb.net/
DATABASE_NAME=job_assistant
CORS_ORIGINS=http://localhost:3000
```

6. **Run backend server**:
```bash
uvicorn main:app --reload --port 8000
```

### Frontend Setup

1. **Navigate to frontend folder**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Set up environment variables**:
Create `.env.local` file:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. **Run development server**:
```bash
npm run dev
```

5. **Open browser**:
Navigate to `http://localhost:3000`

## 📁 Project Structure

```
MP/
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   ├── resume_routes.py
│   │   │   ├── job_routes.py
│   │   │   └── recommendation_routes.py
│   │   ├── services/
│   │   │   ├── resume_parser.py
│   │   │   ├── skill_extractor.py
│   │   │   ├── job_classifier.py
│   │   │   ├── similarity_matcher.py
│   │   │   └── recommendation_engine.py
│   │   ├── models/
│   │   │   ├── database.py
│   │   │   └── schemas.py
│   │   └── utils/
│   │       └── config.py
│   ├── main.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── app/
│   │   ├── page.tsx (landing)
│   │   ├── upload/
│   │   ├── analysis/
│   │   └── recommendations/
│   ├── components/
│   │   ├── FileUpload.tsx
│   │   ├── SkillMatchChart.tsx
│   │   ├── ResumeAnalysis.tsx
│   │   └── InterviewQuestions.tsx
│   ├── lib/
│   │   └── api.ts
│   ├── package.json
│   └── .env.local
└── docker-compose.yml
```

## 🎯 API Endpoints

### Resume Management
- `POST /api/resume/upload` - Upload and parse resume
- `POST /api/resume/analyze` - Analyze resume structure
- `GET /api/resume/{id}` - Get resume details

### Job Analysis
- `POST /api/job/analyze` - Classify job description
- `POST /api/job/match` - Match resume to job posting
- `GET /api/job/requirements/{id}` - Extract job requirements

### Recommendations
- `POST /api/recommendations/skills` - Get skill gap analysis
- `POST /api/recommendations/interview` - Generate interview questions
- `POST /api/recommendations/improve` - Get resume improvement tips

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## 🚢 Deployment

### Backend (Railway/Render)
1. Push code to GitHub
2. Connect repository to Railway/Render
3. Add environment variables
4. Deploy

### Frontend (Vercel)
```bash
cd frontend
vercel --prod
```

## 📦 Third-Party Services

### Required:
- **MongoDB Atlas** (Free): https://www.mongodb.com/cloud/atlas/register
  - Create cluster
  - Get connection string
  - Whitelist IP addresses

### Optional:
- **OpenAI API** (for enhanced features): https://platform.openai.com/api-keys

## 🤖 AI Models Used

1. **BERT** (`bert-base-uncased`) - Job classification
2. **Sentence Transformers** (`all-MiniLM-L6-v2`) - Semantic similarity
3. **spaCy** (`en_core_web_sm`) - Named Entity Recognition

Models are automatically downloaded on first run (~500MB total).

## 📝 Usage

1. **Upload Resume**: Drag and drop your PDF/DOCX resume
2. **Add Job Description** (optional): Paste job posting text
3. **Analyze**: Click analyze to get AI insights
4. **View Results**: See skill matches, missing sections, and recommendations
5. **Improve**: Follow suggestions to enhance your resume

## 🎓 Academic Notes

This project demonstrates:
- NLP techniques (tokenization, NER, classification)
- Transformer models (BERT architecture)
- Semantic similarity using embeddings
- Full-stack development with modern frameworks
- Production-ready API design
- Database integration

## 📄 License

MIT License - Academic Project

## 👤 Author

Mini Project - Artificial Intelligence Course
EEX6340 / EEX7340
