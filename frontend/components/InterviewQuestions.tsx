'use client';

import React, { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { InterviewQuestion } from '@/lib/api';
import { MessageSquare, Brain, Code, Users } from 'lucide-react';
import InteractiveQuestion from './InterviewQuestionInteractive';

interface InterviewQuestionsProps {
    questions: InterviewQuestion[];
}

export default function InterviewQuestions({ questions }: InterviewQuestionsProps) {
    const getCategoryIcon = (category: string) => {
        switch (category.toLowerCase()) {
            case 'technical':
                return <Code className="w-5 h-5" />;
            case 'behavioral':
                return <Users className="w-5 h-5" />;
            case 'problem-solving':
                return <Brain className="w-5 h-5" />;
            default:
                return <MessageSquare className="w-5 h-5" />;
        }
    };

    const getDifficultyColor = (difficulty: string) => {
        switch (difficulty.toLowerCase()) {
            case 'easy':
                return 'bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-400';
            case 'medium':
                return 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900/30 dark:text-yellow-400';
            case 'hard':
                return 'bg-red-100 text-red-800 dark:bg-red-900/30 dark:text-red-400';
            default:
                return 'bg-gray-100 text-gray-800 dark:bg-gray-900/30 dark:text-gray-400';
        }
    };

    const groupedQuestions = questions.reduce((acc, question) => {
        if (!acc[question.category]) {
            acc[question.category] = [];
        }
        acc[question.category].push(question);
        return acc;
    }, {} as Record<string, InterviewQuestion[]>);

    return (
        <div className="space-y-6 animate-fade-in">
            <Card className="border-purple-200 dark:border-purple-800">
                <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                        <MessageSquare className="w-6 h-6 text-purple-600" />
                        Practice Interview Questions
                    </CardTitle>
                    <CardDescription>
                        AI-generated questions tailored to your role and skills ({questions.length} total)
                    </CardDescription>
                </CardHeader>
            </Card>

            {Object.entries(groupedQuestions).map(([category, categoryQuestions]) => (
                <Card key={category}>
                    <CardHeader>
                        <CardTitle className="flex items-center gap-2 text-xl">
                            {getCategoryIcon(category)}
                            {category}
                            <Badge variant="secondary">{categoryQuestions.length}</Badge>
                        </CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="space-y-4">
                            {categoryQuestions.map((question, index) => {
                                const key = `${category}-${index}`;
                                return (
                                    <InteractiveQuestion
                                        key={key}
                                        index={index}
                                        question={question}
                                    />
                                );
                            })}
                        </div>
                    </CardContent>
                </Card>
            ))}
        </div>
    );
}
