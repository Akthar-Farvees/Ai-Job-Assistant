'use client';

import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import {
    Sparkles,
    FileText,
    Target,
    TrendingUp,
    CheckCircle2,
    Brain,
    Zap,
    Shield
} from "lucide-react";

export default function Home() {
    return (
        <main className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-purple-900">
            {/* Hero Section */}
            <section className="container mx-auto px-4 py-20">
                <div className="text-center space-y-6 animate-fade-in">
                    <div className="inline-flex items-center gap-2 bg-purple-100 dark:bg-purple-900/30 px-4 py-2 rounded-full text-purple-700 dark:text-purple-300 text-sm font-medium">
                        <Sparkles className="w-4 h-4" />
                        <span>AI-Powered Career Assistant</span>
                    </div>

                    <h1 className="text-5xl md:text-7xl font-bold tracking-tight">
                        <span className="text-gradient">Transform Your</span>
                        <br />
                        Job Applications
                    </h1>

                    <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
                        Leverage cutting-edge AI and NLP to analyze your resume, match it with jobs,
                        and get personalized recommendations to land your dream role.
                    </p>

                    <div className="flex flex-col sm:flex-row gap-4 justify-center pt-4">
                        <Link href="/upload">
                            <Button size="lg" className="group text-lg px-8 py-6">
                                Get Started
                                <Zap className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
                            </Button>
                        </Link>
                        <Button size="lg" variant="outline" className="text-lg px-8 py-6">
                            View Demo
                        </Button>
                    </div>
                </div>
            </section>

            {/* Features Section */}
            <section className="container mx-auto px-4 py-16">
                <div className="text-center mb-12">
                    <h2 className="text-3xl md:text-4xl font-bold mb-4">
                        Powered by Advanced <span className="text-gradient">AI & NLP</span>
                    </h2>
                    <p className="text-gray-600 dark:text-gray-300 text-lg">
                        Using BERT, spaCy, and state-of-the-art machine learning models
                    </p>
                </div>

                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                    <Card className="hover-lift border-2 hover:border-purple-300 dark:hover:border-purple-700 transition-all">
                        <CardHeader>
                            <div className="w-12 h-12 rounded-lg bg-purple-100 dark:bg-purple-900/30 flex items-center justify-center mb-4">
                                <FileText className="w-6 h-6 text-purple-600 dark:text-purple-400" />
                            </div>
                            <CardTitle>Resume Analysis</CardTitle>
                            <CardDescription>
                                Upload your resume and get instant AI-powered analysis of structure, content, and ATS compatibility.
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <ul className="space-y-2 text-sm">
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Section detection & validation</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>PDF & DOCX support</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>ATS optimization score</span>
                                </li>
                            </ul>
                        </CardContent>
                    </Card>

                    <Card className="hover-lift border-2 hover:border-purple-300 dark:hover:border-purple-700 transition-all">
                        <CardHeader>
                            <div className="w-12 h-12 rounded-lg bg-pink-100 dark:bg-pink-900/30 flex items-center justify-center mb-4">
                                <Brain className="w-6 h-6 text-pink-600 dark:text-pink-400" />
                            </div>
                            <CardTitle>Skill Extraction</CardTitle>
                            <CardDescription>
                                Advanced NER using spaCy to identify technical and soft skills from your resume.
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <ul className="space-y-2 text-sm">
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Technical skill detection</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Soft skill recognition</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Industry-specific skills</span>
                                </li>
                            </ul>
                        </CardContent>
                    </Card>

                    <Card className="hover-lift border-2 hover:border-purple-300 dark:hover:border-purple-700 transition-all">
                        <CardHeader>
                            <div className="w-12 h-12 rounded-lg bg-blue-100 dark:bg-blue-900/30 flex items-center justify-center mb-4">
                                <Target className="w-6 h-6 text-blue-600 dark:text-blue-400" />
                            </div>
                            <CardTitle>Job Matching</CardTitle>
                            <CardDescription>
                                BERT-powered semantic matching to find the perfect fit between your resume and job postings.
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <ul className="space-y-2 text-sm">
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Semantic similarity scoring</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Job level classification</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Domain categorization</span>
                                </li>
                            </ul>
                        </CardContent>
                    </Card>

                    <Card className="hover-lift border-2 hover:border-purple-300 dark:hover:border-purple-700 transition-all">
                        <CardHeader>
                            <div className="w-12 h-12 rounded-lg bg-green-100 dark:bg-green-900/30 flex items-center justify-center mb-4">
                                <TrendingUp className="w-6 h-6 text-green-600 dark:text-green-400" />
                            </div>
                            <CardTitle>Gap Analysis</CardTitle>
                            <CardDescription>
                                Identify missing skills and sections to improve your resume's competitiveness.
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <ul className="space-y-2 text-sm">
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Missing skill identification</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Section completeness check</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Priority recommendations</span>
                                </li>
                            </ul>
                        </CardContent>
                    </Card>

                    <Card className="hover-lift border-2 hover:border-purple-300 dark:hover:border-purple-700 transition-all">
                        <CardHeader>
                            <div className="w-12 h-12 rounded-lg bg-yellow-100 dark:bg-yellow-900/30 flex items-center justify-center mb-4">
                                <Shield className="w-6 h-6 text-yellow-600 dark:text-yellow-400" />
                            </div>
                            <CardTitle>Interview Prep</CardTitle>
                            <CardDescription>
                                Get AI-generated practice questions tailored to your target role and skills.
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <ul className="space-y-2 text-sm">
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Role-specific questions</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Difficulty levels</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Behavioral & technical</span>
                                </li>
                            </ul>
                        </CardContent>
                    </Card>

                    <Card className="hover-lift border-2 hover:border-purple-300 dark:hover:border-purple-700 transition-all">
                        <CardHeader>
                            <div className="w-12 h-12 rounded-lg bg-indigo-100 dark:bg-indigo-900/30 flex items-center justify-center mb-4">
                                <Sparkles className="w-6 h-6 text-indigo-600 dark:text-indigo-400" />
                            </div>
                            <CardTitle>Smart Recommendations</CardTitle>
                            <CardDescription>
                                Receive actionable suggestions to enhance your resume and boost your chances.
                            </CardDescription>
                        </CardHeader>
                        <CardContent>
                            <ul className="space-y-2 text-sm">
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Content improvements</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Learning resource links</span>
                                </li>
                                <li className="flex items-center gap-2">
                                    <CheckCircle2 className="w-4 h-4 text-green-600" />
                                    <span>Impact assessment</span>
                                </li>
                            </ul>
                        </CardContent>
                    </Card>
                </div>
            </section>

            {/* Tech Stack Section */}
            <section className="container mx-auto px-4 py-16">
                <div className="glass-card rounded-2xl p-8 md:p-12">
                    <div className="text-center mb-8">
                        <h2 className="text-3xl md:text-4xl font-bold mb-4">
                            Built with <span className="text-gradient">Cutting-Edge Technology</span>
                        </h2>
                        <p className="text-gray-600 dark:text-gray-300">
                            Production-ready architecture using industry-leading frameworks
                        </p>
                    </div>

                    <div className="grid md:grid-cols-3 gap-8">
                        <div className="text-center space-y-3">
                            <h3 className="text-xl font-semibold">Frontend</h3>
                            <div className="space-y-2 text-gray-600 dark:text-gray-300">
                                <p>Next.js 14 + TypeScript</p>
                                <p>Tailwind CSS</p>
                                <p>Recharts Visualization</p>
                            </div>
                        </div>

                        <div className="text-center space-y-3">
                            <h3 className="text-xl font-semibold">AI/ML</h3>
                            <div className="space-y-2 text-gray-600 dark:text-gray-300">
                                <p>BERT Transformers</p>
                                <p>spaCy NER</p>
                                <p>Sentence Transformers</p>
                            </div>
                        </div>

                        <div className="text-center space-y-3">
                            <h3 className="text-xl font-semibold">Backend</h3>
                            <div className="space-y-2 text-gray-600 dark:text-gray-300">
                                <p>FastAPI + Python</p>
                                <p>MongoDB</p>
                                <p>Docker Ready</p>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            {/* CTA Section */}
            <section className="container mx-auto px-4 py-20">
                <div className="bg-gradient-to-r from-purple-600 to-pink-600 rounded-2xl p-12 text-center text-white">
                    <h2 className="text-4xl font-bold mb-4">
                        Ready to Transform Your Career?
                    </h2>
                    <p className="text-xl mb-8 opacity-90">
                        Start analyzing your resume now and get AI-powered insights in seconds
                    </p>
                    <Link href="/upload">
                        <Button size="lg" variant="secondary" className="text-lg px-8 py-6">
                            Upload Your Resume
                            <Sparkles className="ml-2 w-5 h-5" />
                        </Button>
                    </Link>
                </div>
            </section>

            {/* Footer */}
            <footer className="container mx-auto px-4 py-8 border-t">
                <div className="text-center text-gray-600 dark:text-gray-400">
                    <p>AI Job Application Assistant | Mini Project - Artificial Intelligence Course</p>
                    <p className="text-sm mt-2">EEX6340 / EEX7340</p>
                </div>
            </footer>
        </main>
    );
}
