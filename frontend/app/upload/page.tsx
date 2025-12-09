'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import FileUpload from '@/components/FileUpload';
import { uploadResume, analyzeJob } from '@/lib/api';
import { ArrowLeft, ArrowRight, Loader2, Upload as UploadIcon } from 'lucide-react';

export default function UploadPage() {
    const router = useRouter();
    const [resumeFile, setResumeFile] = useState<File | null>(null);
    const [jobDescription, setJobDescription] = useState('');
    const [isUploading, setIsUploading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleAnalyze = async () => {
        if (!resumeFile) {
            setError('Please upload a resume first');
            return;
        }

        setIsUploading(true);
        setError(null);

        try {
            // Upload resume
            const uploadResult = await uploadResume(resumeFile);

            // Store data in sessionStorage for the analysis page
            sessionStorage.setItem('resumeId', uploadResult.resume_id);
            sessionStorage.setItem('resumeText', uploadResult.text);

            if (jobDescription.trim()) {
                sessionStorage.setItem('jobDescription', jobDescription);
            }

            // Navigate to analysis page
            router.push('/analysis');
        } catch (err: any) {
            console.error('Upload error:', err);
            setError(err.response?.data?.detail || 'Failed to upload resume. Please try again.');
        } finally {
            setIsUploading(false);
        }
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-purple-900">
            <div className="container mx-auto px-4 py-8">
                {/* Header */}
                <div className="mb-8">
                    <Link href="/">
                        <Button variant="ghost" className="mb-4">
                            <ArrowLeft className="w-4 h-4 mr-2" />
                            Back to Home
                        </Button>
                    </Link>
                    <h1 className="text-4xl font-bold mb-2">
                        Upload Your <span className="text-gradient">Resume</span>
                    </h1>
                    <p className="text-gray-600 dark:text-gray-300 text-lg">
                        Get AI-powered insights and recommendations in seconds
                    </p>
                </div>

                <div className="grid lg:grid-cols-2 gap-6">
                    {/* Upload Section */}
                    <Card className="lg:sticky lg:top-8 h-fit">
                        <CardHeader>
                            <CardTitle className="flex items-center gap-2">
                                <UploadIcon className="w-5 h-5" />
                                Step 1: Upload Resume
                            </CardTitle>
                            <CardDescription>
                                Upload your resume in PDF or DOCX format (required)
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <FileUpload
                                onFileSelect={setResumeFile}
                                selectedFile={resumeFile}
                            />
                        </CardContent>
                    </Card>

                    {/* Job Description Section */}
                    <div className="space-y-6">
                        <Card>
                            <CardHeader>
                                <CardTitle>Step 2: Job Description (Optional)</CardTitle>
                                <CardDescription>
                                    Paste a job description to get personalized matching insights
                                </CardDescription>
                            </CardHeader>
                            <CardContent>
                                <textarea
                                    value={jobDescription}
                                    onChange={(e) => setJobDescription(e.target.value)}
                                    placeholder="Paste the job description here...

Example:
We are looking for a Senior Software Engineer with 5+ years of experience in full-stack development. Required skills: React, Node.js, Python, AWS, Docker..."
                                    className="w-full h-64 p-4 border rounded-lg resize-none focus:outline-none focus:ring-2 focus:ring-purple-500 dark:bg-gray-800 dark:border-gray-700"
                                />
                                <p className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                                    {jobDescription.length} characters
                                </p>
                            </CardContent>
                        </Card>

                        {/* Action Buttons */}
                        <Card className="border-purple-200 dark:border-purple-800 bg-gradient-to-r from-purple-50 to-pink-50 dark:from-purple-900/20 dark:to-pink-900/20">
                            <CardContent className="pt-6">
                                <div className="space-y-4">
                                    <Button
                                        onClick={handleAnalyze}
                                        disabled={!resumeFile || isUploading}
                                        size="lg"
                                        className="w-full text-lg py-6"
                                    >
                                        {isUploading ? (
                                            <>
                                                <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                                                Analyzing...
                                            </>
                                        ) : (
                                            <>
                                                Analyze Resume
                                                <ArrowRight className="w-5 h-5 ml-2" />
                                            </>
                                        )}
                                    </Button>

                                    {error && (
                                        <div className="p-4 bg-red-100 dark:bg-red-900/30 border border-red-300 dark:border-red-700 rounded-lg">
                                            <p className="text-red-800 dark:text-red-400 text-sm">{error}</p>
                                        </div>
                                    )}

                                    <div className="text-center text-sm text-gray-600 dark:text-gray-400">
                                        <p className="mb-2">What happens next:</p>
                                        <ul className="text-left space-y-1 pl-4">
                                            <li>✓ Resume structure analysis</li>
                                            <li>✓ Skill extraction using NER</li>
                                            <li>✓ ATS compatibility check</li>
                                            {jobDescription && <li>✓ Job matching with BERT</li>}
                                            <li>✓ Personalized recommendations</li>
                                        </ul>
                                    </div>
                                </div>
                            </CardContent>
                        </Card>
                    </div>
                </div>
            </div>
        </div>
    );
}
