from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from app.routes import resume_routes, job_routes, recommendation_routes
from app.models.database import connect_db, close_db

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="AI Job Application Assistant API",
    description="AI-powered resume analysis and job matching system",
    version="1.0.0",
)

# CORS configuration
origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads directory
os.makedirs("uploads", exist_ok=True)

# Include routers
app.include_router(resume_routes.router, prefix="/api", tags=["Resume"])
app.include_router(job_routes.router, prefix="/api", tags=["Job"])
app.include_router(recommendation_routes.router, prefix="/api", tags=["Recommendations"])

# Event handlers
@app.on_event("startup")
async def startup_event():
    await connect_db()
    print("✓ Database initialized")
    print("✓ Loading AI models...")
    # Models will be loaded on first use to save startup time

@app.on_event("shutdown")
async def shutdown_event():
    await close_db()
    print("✓ Database shutdown complete")

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "AI Job Application Assistant API",
        "version": "1.0.0",
        "docs": "/docs",
    }

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy"}
