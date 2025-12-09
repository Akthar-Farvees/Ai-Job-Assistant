import axios from 'axios';

// Normalize API URL to handle values like ':8000' or 'localhost:8000'
const rawApiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
let API_URL = rawApiUrl;
if (API_URL.startsWith(':')) {
    API_URL = `http://localhost${API_URL}`;
} else if (!API_URL.startsWith('http://') && !API_URL.startsWith('https://')) {
    API_URL = `http://${API_URL}`;
}

const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export interface ResumeAnalysisResult {
    id: string;
    sections: {
        name: string;
        found: boolean;
        content?: string;
    }[];
    skills: string[];
    missing_sections: string[];
    ats_score: number;
}

export interface JobMatchResult {
    match_score: number;
    matching_skills: string[];
    missing_skills: string[];
    job_level: string;
    job_domain: string;
    key_requirements: string[];
}

export interface SkillRecommendation {
    skill: string;
    priority: 'high' | 'medium' | 'low';
    resources: string[];
}

export interface InterviewQuestion {
    question: string;
    category: string;
    difficulty: string;
}

export interface ResumeImprovement {
    section: string;
    current: string;
    suggestion: string;
    impact: string;
}

// Resume APIs
export const uploadResume = async (file: File): Promise<{ resume_id: string; text: string }> => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post('/api/resume/upload', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });

    return response.data;
};

export const analyzeResume = async (resumeId: string): Promise<ResumeAnalysisResult> => {
    const response = await api.post('/api/resume/analyze', { resume_id: resumeId });
    return response.data;
};

export const getResume = async (resumeId: string) => {
    const response = await api.get(`/api/resume/${resumeId}`);
    return response.data;
};

// Job APIs
export const analyzeJob = async (jobDescription: string): Promise<{
    job_level: string;
    job_domain: string;
    key_requirements: string[];
    required_skills: string[];
}> => {
    const response = await api.post('/api/job/analyze', { job_description: jobDescription });
    return response.data;
};

export const matchResumeToJob = async (
    resumeId: string,
    jobDescription: string
): Promise<JobMatchResult> => {
    const response = await api.post('/api/job/match', {
        resume_id: resumeId,
        job_description: jobDescription,
    });
    return response.data;
};

// Recommendation APIs
export const getSkillRecommendations = async (
    resumeId: string,
    targetJob?: string
): Promise<SkillRecommendation[]> => {
    const response = await api.post('/api/recommendations/skills', {
        resume_id: resumeId,
        target_job: targetJob,
    });
    return response.data;
};

export const getInterviewQuestions = async (
    jobRole: string,
    skills: string[]
): Promise<InterviewQuestion[]> => {
    const response = await api.post('/api/recommendations/interview', {
        job_role: jobRole,
        skills: skills,
    });
    return response.data;
};

export const getResumeImprovements = async (
    resumeId: string
): Promise<ResumeImprovement[]> => {
    const response = await api.post('/api/recommendations/improve', {
        resume_id: resumeId,
    });
    return response.data;
};

export const practiceInterview = async (
    question: string,
    answer: string,
    skills: string[] = []
): Promise<{ score: number; similarity: number; feedback: string[]; sample_answer: string }> => {
    const response = await api.post('/api/recommendations/interview/practice', {
        question,
        answer,
        skills,
    });
    return response.data;
};

export default api;
