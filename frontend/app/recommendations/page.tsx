'use client';

import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import InterviewQuestions from '@/components/InterviewQuestions';
import {
    getSkillRecommendations,
    getInterviewQuestions,
    getResumeImprovements,
    SkillRecommendation,
    InterviewQuestion,
    ResumeImprovement
} from '@/lib/api';
import { ArrowLeft, Loader2, Lightbulb, TrendingUp, ExternalLink, Sparkles } from 'lucide-react';
import { getPriorityBadgeColor } from '@/lib/utils';

export default function RecommendationsPage() {
    const router = useRouter();
    const [skills, setSkills] = useState<SkillRecommendation[]>([]);
    const [questions, setQuestions] = useState<InterviewQuestion[]>([]);
    const [improvements, setImprovements] = useState<ResumeImprovement[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const loadRecommendations = async () => {
            const resumeId = sessionStorage.getItem('resumeId');
            const jobDesc = sessionStorage.getItem('jobDescription');

            if (!resumeId) {
                router.push('/upload');
                return;
            }

            try {
                const [skillRecs, improvRecs] = await Promise.all([
                    getSkillRecommendations(resumeId, jobDesc || undefined),
                    getResumeImprovements(resumeId),
                ]);

                setSkills(skillRecs);
                setImprovements(improvRecs);

                if (jobDesc) {
                    const qs = await getInterviewQuestions('Software Engineer', skillRecs.map(s => s.skill));
                    setQuestions(qs);
                }
            } catch (err: any) {
                console.error('Recommendations error:', err);
                setError(err.response?.data?.detail || 'Failed to load recommendations');
            } finally {
                setLoading(false);
            }
        };

        loadRecommendations();
    }, [router]);

    if (loading) {
        return (
            <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-purple-900 flex items-center justify-center">
                <Card className="max-w-md w-full mx-4">
                    <CardContent className="pt-6">
                        <div className="text-center space-y-4">
                            <Loader2 className="w-16 h-16 mx-auto animate-spin text-purple-600" />
                            <h2 className="text-2xl font-bold">Generating Recommendations</h2>
                            <p className="text-gray-600 dark:text-gray-400">
                                Creating personalized suggestions for you...
                            </p>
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
                            <h2 className="text-2xl font-bold">Error Loading Recommendations</h2>
                            <p className="text-gray-600 dark:text-gray-400">{error}</p>
                            <Link href="/analysis">
                                <Button>
                                    <ArrowLeft className="w-4 h-4 mr-2" />
                                    Back to Analysis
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
                <div className="mb-8">
                    <Link href="/analysis">
                        <Button variant="ghost" className="mb-4">
                            <ArrowLeft className="w-4 h-4 mr-2" />
                            Back to Analysis
                        </Button>
                    </Link>
                    <h1 className="text-4xl font-bold mb-2">
                        <span className="text-gradient">Personalized</span> Recommendations
                    </h1>
                    <p className="text-gray-600 dark:text-gray-300 text-lg">
                        AI-generated suggestions to improve your resume and skills
                    </p>
                </div>

                <div className="space-y-6">
                    {skills.length > 0 && (
                        <Card className="border-purple-200 dark:border-purple-800">
                            <CardHeader>
                                <CardTitle className="flex items-center gap-2">
                                    <TrendingUp className="w-6 h-6 text-purple-600" />
                                    Skill Recommendations
                                </CardTitle>
                                <CardDescription>
                                    Skills to add or improve for better job matching ({skills.length} total)
                                </CardDescription>
                            </CardHeader>
                            <CardContent>
                                <div className="space-y-4">
                                    {skills.map((skill, index) => (
                                        <div
                                            key={index}
                                            className="p-4 rounded-lg border bg-card hover:bg-accent/50 transition-colors"
                                        >
                                            <div className="flex items-start justify-between mb-3">
                                                <div className="flex items-center gap-3">
                                                    <div className="w-10 h-10 rounded-lg bg-purple-100 dark:bg-purple-900/30 flex items-center justify-center">
                                                        <Sparkles className="w-5 h-5 text-purple-600 dark:text-purple-400" />
                                                    </div>
                                                    <div>
                                                        <h3 className="font-semibold text-lg">{skill.skill}</h3>
                                                    </div>
                                                </div>
                                                <Badge className={getPriorityBadgeColor(skill.priority)}>
                                                    {skill.priority} priority
                                                </Badge>
                                            </div>

                                            {skill.resources.length > 0 && (
                                                <div className="mt-3 space-y-2">
                                                    <p className="text-sm font-medium text-gray-700 dark:text-gray-300">
                                                        Learning Resources:
                                                    </p>
                                                    <div className="flex flex-wrap gap-2">
                                                        {skill.resources.map((resource, idx) => (
                                                            <a
                                                                key={idx}
                                                                href={resource}
                                                                target="_blank"
                                                                rel="noopener noreferrer"
                                                                className="text-sm text-purple-600 dark:text-purple-400 hover:underline flex items-center gap-1"
                                                            >
                                                                <ExternalLink className="w-3 h-3" />
                                                                Resource {idx + 1}
                                                            </a>
                                                        ))}
                                                    </div>
                                                </div>
                                            )}
                                        </div>
                                    ))}
                                </div>
                            </CardContent>
                        </Card>
                    )}

                    {improvements.length > 0 && (
                        <Card className="border-blue-200 dark:border-blue-800">
                            <CardHeader>
                                <CardTitle className="flex items-center gap-2">
                                    <Lightbulb className="w-6 h-6 text-blue-600" />
                                    Resume Improvements
                                </CardTitle>
                                <CardDescription>
                                    Specific suggestions to enhance your resume content
                                </CardDescription>
                            </CardHeader>
                            <CardContent>
                                <div className="space-y-4">
                                    {improvements.map((improvement, index) => (
                                        <div
                                            key={index}
                                            className="p-4 rounded-lg border bg-card"
                                        >
                                            <div className="flex items-center gap-2 mb-3">
                                                <Badge variant="outline">{improvement.section}</Badge>
                                                <Badge className="bg-blue-100 text-blue-800 dark:bg-blue-900/30 dark:text-blue-400">
                                                    {improvement.impact} impact
                                                </Badge>
                                            </div>

                                            <div className="space-y-3">
                                                <div>
                                                    <p className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-1">
                                                        Current:
                                                    </p>
                                                    <p className="text-sm bg-gray-100 dark:bg-gray-800 p-2 rounded">
                                                        {improvement.current}
                                                    </p>
                                                </div>

                                                <div>
                                                    <p className="text-sm font-medium text-green-600 dark:text-green-400 mb-1">
                                                        Suggested:
                                                    </p>
                                                    <p className="text-sm bg-green-50 dark:bg-green-900/20 p-2 rounded border border-green-200 dark:border-green-800">
                                                        {improvement.suggestion}
                                                    </p>
                                                </div>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            </CardContent>
                        </Card>
                    )}

                    {questions.length > 0 && <InterviewQuestions questions={questions} />}

                    <Card className="bg-gradient-to-r from-purple-600 to-pink-600 text-white border-0">
                        <CardContent className="pt-6">
                            <div className="text-center space-y-4">
                                <h3 className="text-2xl font-bold">Ready to Apply?</h3>
                                <p className="text-white/90">
                                    You now have all the insights to improve your resume and ace your interviews!
                                </p>
                                <div className="flex flex-col sm:flex-row gap-4 justify-center pt-4">
                                    <Link href="/upload">
                                        <Button size="lg" variant="secondary">
                                            Analyze Another Resume
                                        </Button>
                                    </Link>
                                    <Link href="/">
                                        <Button size="lg" variant="outline" className="bg-white/10 border-white/30 text-white hover:bg-white/20">
                                            Back to Home
                                        </Button>
                                    </Link>
                                </div>
                            </div>
                        </CardContent>
                    </Card>
                </div>
            </div>
        </div>
    );
}
