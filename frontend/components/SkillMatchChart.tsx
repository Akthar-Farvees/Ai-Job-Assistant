'use client';

import React from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { Badge } from '@/components/ui/badge';
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';
import { JobMatchResult } from '@/lib/api';
import { formatSkillMatchScore, getScoreColor } from '@/lib/utils';
import { Target, TrendingUp, Award } from 'lucide-react';

interface SkillMatchChartProps {
    matchResult: JobMatchResult;
}

const COLORS = ['#10b981', '#ef4444', '#6366f1'];

export default function SkillMatchChart({ matchResult }: SkillMatchChartProps) {
    const pieData = [
        { name: 'Matching Skills', value: matchResult.matching_skills.length },
        { name: 'Missing Skills', value: matchResult.missing_skills.length },
    ];

    return (
        <div className="space-y-6 animate-fade-in">
            {/* Overall Match Score */}
            <Card className="border-2 border-purple-200 dark:border-purple-800">
                <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                        <Target className="w-5 h-5 text-purple-600" />
                        Job Match Score
                    </CardTitle>
                    <CardDescription>
                        How well your resume aligns with this job posting
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="space-y-4">
                        <div className="flex items-center justify-between">
                            <span className={`text-4xl font-bold ${getScoreColor(matchResult.match_score)}`}>
                                {formatSkillMatchScore(matchResult.match_score)}
                            </span>
                            <Badge className={`text-lg px-4 py-2 ${matchResult.match_score >= 0.8 ? 'bg-green-100 text-green-800' :
                                    matchResult.match_score >= 0.6 ? 'bg-yellow-100 text-yellow-800' :
                                        'bg-red-100 text-red-800'
                                }`}>
                                {matchResult.match_score >= 0.8 ? 'Strong Match' :
                                    matchResult.match_score >= 0.6 ? 'Moderate Match' :
                                        'Weak Match'}
                            </Badge>
                        </div>
                        <Progress value={matchResult.match_score * 100} className="h-4" />
                    </div>
                </CardContent>
            </Card>

            {/* Job Classification */}
            <div className="grid md:grid-cols-2 gap-4">
                <Card>
                    <CardHeader>
                        <CardTitle className="text-lg flex items-center gap-2">
                            <Award className="w-5 h-5" />
                            Job Level
                        </CardTitle>
                    </CardHeader>
                    <CardContent>
                        <Badge variant="outline" className="text-lg px-4 py-2">
                            {matchResult.job_level}
                        </Badge>
                    </CardContent>
                </Card>

                <Card>
                    <CardHeader>
                        <CardTitle className="text-lg flex items-center gap-2">
                            <TrendingUp className="w-5 h-5" />
                            Domain
                        </CardTitle>
                    </CardHeader>
                    <CardContent>
                        <Badge variant="outline" className="text-lg px-4 py-2">
                            {matchResult.job_domain}
                        </Badge>
                    </CardContent>
                </Card>
            </div>

            {/* Skills Breakdown Chart */}
            <Card>
                <CardHeader>
                    <CardTitle>Skills Breakdown</CardTitle>
                    <CardDescription>
                        Visual representation of your skill alignment
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="h-64">
                        <ResponsiveContainer width="100%" height="100%">
                            <PieChart>
                                <Pie
                                    data={pieData}
                                    cx="50%"
                                    cy="50%"
                                    labelLine={false}
                                    label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                                    outerRadius={80}
                                    fill="#8884d8"
                                    dataKey="value"
                                >
                                    {pieData.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                    ))}
                                </Pie>
                                <Tooltip />
                                <Legend />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                </CardContent>
            </Card>

            {/* Matching Skills */}
            <Card className="border-green-200 dark:border-green-800">
                <CardHeader>
                    <CardTitle className="text-green-700 dark:text-green-400">
                        ✓ Matching Skills ({matchResult.matching_skills.length})
                    </CardTitle>
                    <CardDescription>
                        Skills you have that match the job requirements
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="flex flex-wrap gap-2">
                        {matchResult.matching_skills.map((skill, index) => (
                            <Badge key={index} className="bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-400">
                                {skill}
                            </Badge>
                        ))}
                    </div>
                </CardContent>
            </Card>

            {/* Missing Skills */}
            {matchResult.missing_skills.length > 0 && (
                <Card className="border-red-200 dark:border-red-800">
                    <CardHeader>
                        <CardTitle className="text-red-700 dark:text-red-400">
                            ✗ Missing Skills ({matchResult.missing_skills.length})
                        </CardTitle>
                        <CardDescription>
                            Skills required by the job that you should consider adding
                        </CardDescription>
                    </CardHeader>
                    <CardContent>
                        <div className="flex flex-wrap gap-2">
                            {matchResult.missing_skills.map((skill, index) => (
                                <Badge key={index} variant="destructive">
                                    {skill}
                                </Badge>
                            ))}
                        </div>
                    </CardContent>
                </Card>
            )}

            {/* Key Requirements */}
            <Card>
                <CardHeader>
                    <CardTitle>Key Job Requirements</CardTitle>
                    <CardDescription>
                        Critical requirements extracted from the job description
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <ul className="space-y-2">
                        {matchResult.key_requirements.map((req, index) => (
                            <li key={index} className="flex items-start gap-2 text-sm">
                                <div className="w-1.5 h-1.5 rounded-full bg-purple-600 mt-2" />
                                <span>{req}</span>
                            </li>
                        ))}
                    </ul>
                </CardContent>
            </Card>
        </div>
    );
}
