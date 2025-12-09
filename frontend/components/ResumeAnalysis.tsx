'use client';

import React from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { Badge } from '@/components/ui/badge';
import { CheckCircle, AlertCircle, XCircle } from 'lucide-react';
import { ResumeAnalysisResult } from '@/lib/api';
import { getScoreColor, formatSkillMatchScore, getScoreBgColor } from '@/lib/utils';

interface ResumeAnalysisProps {
    analysis: ResumeAnalysisResult;
}

export default function ResumeAnalysis({ analysis }: ResumeAnalysisProps) {
    const getSectionIcon = (found: boolean) => {
        return found ? (
            <CheckCircle className="w-5 h-5 text-green-600" />
        ) : (
            <XCircle className="w-5 h-5 text-red-600" />
        );
    };

    return (
        <div className="space-y-6 animate-fade-in">
            {/* ATS Score */}
            <Card>
                <CardHeader>
                    <CardTitle>ATS Compatibility Score</CardTitle>
                    <CardDescription>
                        How well your resume will perform with Applicant Tracking Systems
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="space-y-4">
                        <div className="flex items-center justify-between">
                            <span className="text-3xl font-bold">{formatSkillMatchScore(analysis.ats_score)}</span>
                            <Badge className={getScoreBgColor(analysis.ats_score)}>
                                {analysis.ats_score >= 0.8 ? 'Excellent' : analysis.ats_score >= 0.6 ? 'Good' : 'Needs Improvement'}
                            </Badge>
                        </div>
                        <Progress value={analysis.ats_score * 100} className="h-3" />
                        <p className="text-sm text-gray-600 dark:text-gray-400">
                            {analysis.ats_score >= 0.8
                                ? 'Your resume is well-optimized for ATS systems!'
                                : analysis.ats_score >= 0.6
                                    ? 'Your resume is decent but has room for improvement.'
                                    : 'Consider addressing the missing sections below to improve your ATS score.'}
                        </p>
                    </div>
                </CardContent>
            </Card>

            {/* Resume Sections */}
            <Card>
                <CardHeader>
                    <CardTitle>Resume Structure</CardTitle>
                    <CardDescription>
                        Analysis of key sections in your resume
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="space-y-3">
                        {analysis.sections.map((section, index) => (
                            <div
                                key={index}
                                className="flex items-center justify-between p-3 rounded-lg border bg-card hover:bg-accent/50 transition-colors"
                            >
                                <div className="flex items-center gap-3">
                                    {getSectionIcon(section.found)}
                                    <div>
                                        <p className="font-medium">{section.name}</p>
                                        {section.content && (
                                            <p className="text-xs text-gray-500 dark:text-gray-400 line-clamp-1">
                                                {section.content}
                                            </p>
                                        )}
                                    </div>
                                </div>
                                <Badge variant={section.found ? 'default' : 'destructive'}>
                                    {section.found ? 'Found' : 'Missing'}
                                </Badge>
                            </div>
                        ))}
                    </div>
                </CardContent>
            </Card>

            {/* Extracted Skills */}
            <Card>
                <CardHeader>
                    <CardTitle>Extracted Skills</CardTitle>
                    <CardDescription>
                        Skills identified from your resume using NER
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    {analysis.skills.length > 0 ? (
                        <div className="flex flex-wrap gap-2">
                            {analysis.skills.map((skill, index) => (
                                <Badge key={index} variant="secondary" className="px-3 py-1">
                                    {skill}
                                </Badge>
                            ))}
                        </div>
                    ) : (
                        <div className="text-center py-8 text-gray-500 dark:text-gray-400">
                            <AlertCircle className="w-12 h-12 mx-auto mb-2 opacity-50" />
                            <p>No skills detected. Consider adding a skills section to your resume.</p>
                        </div>
                    )}
                </CardContent>
            </Card>

            {/* Missing Sections */}
            {analysis.missing_sections.length > 0 && (
                <Card className="border-yellow-300 dark:border-yellow-700">
                    <CardHeader>
                        <CardTitle className="flex items-center gap-2">
                            <AlertCircle className="w-5 h-5 text-yellow-600" />
                            Missing Sections
                        </CardTitle>
                        <CardDescription>
                            Important sections that could strengthen your resume
                        </CardDescription>
                    </CardHeader>
                    <CardContent>
                        <ul className="space-y-2">
                            {analysis.missing_sections.map((section, index) => (
                                <li key={index} className="flex items-center gap-2 text-sm">
                                    <div className="w-2 h-2 rounded-full bg-yellow-600" />
                                    <span>{section}</span>
                                </li>
                            ))}
                        </ul>
                    </CardContent>
                </Card>
            )}
        </div>
    );
}
