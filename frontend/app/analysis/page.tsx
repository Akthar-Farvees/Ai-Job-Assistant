'use client';

import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import ResumeAnalysis from '@/components/ResumeAnalysis';
import SkillMatchChart from '@/components/SkillMatchChart';
import {
    analyzeResume,
    matchResumeToJob,
    ResumeAnalysisResult,
    JobMatchResult
} from '@/lib/api';
import { ArrowLeft, ArrowRight, Loader2, FileText, Target } from 'lucide-react';

export default function AnalysisPage() {
    const router = useRouter();
    const [resumeId, setResumeId] = useState<string | null>(null);
    const [jobDescription, setJobDescription] = useState<string | null>(null);
    const [resumeAnalysis, setResumeAnalysis] = useState<ResumeAnalysisResult | null>(null);
    const [jobMatch, setJobMatch] = useState<JobMatchResult | null>(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const loadData = async () => {
            // Get data from sessionStorage
            const storedResumeId = sessionStorage.getItem('resumeId');
            const storedJobDesc = sessionStorage.getItem('jobDescription');

            if (!storedResumeId) {
                router.push('/upload');
                return;
            }

            setResumeId(storedResumeId);
            setJobDescription(storedJobDesc);

            try {
                // Analyze resume
                const analysis = await analyzeResume(storedResumeId);
                setResumeAnalysis(analysis);

                // If job description provided, match resume to job
                if (storedJobDesc) {
                    const match = await matchResumeToJob(storedResumeId, storedJobDesc);
                    setJobMatch(match);
                }
            } catch (err: any) {
                console.error('Analysis error:', err);
                setError(err.response?.data?.detail || 'Failed to analyze resume');
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, [router]);

    const handleContinue = () => {
        router.push('/recommendations');
    };

    if (loading) {
        return (
            <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-purple-900 flex items-center justify-center">
                <Card className="max-w-md w-full mx-4">
                    <CardContent className="pt-6">
                        <div className="text-center space-y-4">
                            <Loader2 className="w-16 h-16 mx-auto animate-spin text-purple-600" />
                            <h2 className="text-2xl font-bold">Analyzing Your Resume</h2>
                            <p className="text-gray-600 dark:text-gray-400">
                                Our AI is processing your resume using BERT and spaCy...
                            </p>
                            <div className="space-y-2 text-sm text-gray-500">
                                <p>✓ Extracting text content</p>
                                <p>✓ Identifying sections</p>
                                <p>✓ Detecting skills with NER</p>
                                {jobDescription && <p>✓ Matching with job requirements</p>}
                            </div>
                        </div>
                    </CardContent>
                </Card>
            </div>
        );
    }

    if (error) {
        return (
            <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-purple-900 flex items-center justify-center">
                <Card className="max-w-md w-full mx-4 border-red-300 dark:border-red-700">
                    <CardContent className="pt-6">
                        <div className="text-center space-y-4">
                            <div className="text-red-600 dark:text-red-400 text-5xl">⚠️</div>
                            <h2 className="text-2xl font-bold">Analysis Failed</h2>
                            <p className="text-gray-600 dark:text-gray-400">{error}</p>
                            <Link href="/upload">
                                <Button>
                                    <ArrowLeft className="w-4 h-4 mr-2" />
                                    Try Again
                                </Button>
                            </Link>
                        </div>
                    </CardContent>
                </Card>
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-purple-900">
            <div className="container mx-auto px-4 py-8">
                {/* Header */}
                <div className="mb-8">
                    <Link href="/upload">
                        <Button variant="ghost" className="mb-4">
                            <ArrowLeft className="w-4 h-4 mr-2" />
                            Back to Upload
                        </Button>
                    </Link>
                    <h1 className="text-4xl font-bold mb-2">
                        Analysis <span className="text-gradient">Results</span>
                    </h1>
                    <p className="text-gray-600 dark:text-gray-300 text-lg">
                        AI-powered insights from your resume
                    </p>
                </div>

                {/* Analysis Results */}
                <Tabs defaultValue="resume" className="space-y-6">
                    <TabsList className="grid w-full max-w-md grid-cols-2">
                        <TabsTrigger value="resume" className="flex items-center gap-2">
                            <FileText className="w-4 h-4" />
                            Resume Analysis
                        </TabsTrigger>
                        {jobMatch && (
                            <TabsTrigger value="job-match" className="flex items-center gap-2">
                                <Target className="w-4 h-4" />
                                Job Match
                            </TabsTrigger>
                        )}
                    </TabsList>

                    <TabsContent value="resume">
                        {resumeAnalysis && <ResumeAnalysis analysis={resumeAnalysis} />}
                    </TabsContent>

                    {jobMatch && (
                        <TabsContent value="job-match">
                            <SkillMatchChart matchResult={jobMatch} />
                        </TabsContent>
                    )}
                </Tabs>

                {/* Continue Button */}
                <div className="mt-8 flex justify-center">
                    <Button size="lg" onClick={handleContinue} className="px-8 py-6 text-lg">
                        View Recommendations
                        <ArrowRight className="w-5 h-5 ml-2" />
                    </Button>
                </div>
            </div>
        </div>
    );
}
