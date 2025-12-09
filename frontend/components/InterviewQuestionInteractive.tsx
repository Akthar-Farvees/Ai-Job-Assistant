'use client';

import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { InterviewQuestion } from '@/lib/api';
import api, { practiceInterview } from '@/lib/api';
import { Button } from '@/components/ui/button';

interface Props {
    index: number;
    question: InterviewQuestion;
}

export default function InteractiveQuestion({ index, question }: Props) {
    const [expanded, setExpanded] = useState(false);
    const [answer, setAnswer] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<null | { score: number; similarity: number; feedback: string[]; sample_answer: string }>(null);

    const submit = async () => {
        setLoading(true);
        try {
            const res = await practiceInterview(question.question, answer, []);
            setResult(res);
        } catch (e) {
            console.error(e);
            setResult({ score: 0, similarity: 0, feedback: ['Error evaluating answer'], sample_answer: '' });
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="p-4 rounded-lg border bg-card hover:bg-accent/50 transition-colors">
            <div className="flex items-start justify-between gap-4 mb-2">
                <span className="text-sm font-semibold text-purple-600 dark:text-purple-400">Q{index + 1}</span>
                <div className="flex gap-2 items-center">
                    <Badge className="bg-yellow-100 text-yellow-800 dark:bg-yellow-900/30 dark:text-yellow-400">{question.difficulty}</Badge>
                    <Button size="sm" variant="outline" onClick={() => setExpanded((v) => !v)}>
                        {expanded ? 'Hide' : 'Practice'}
                    </Button>
                </div>
            </div>
            <p className="text-base leading-relaxed mb-3">{question.question}</p>

            {expanded && (
                <div className="space-y-3">
                    <textarea
                        className="w-full p-2 rounded border"
                        rows={6}
                        value={answer}
                        onChange={(e) => setAnswer(e.target.value)}
                        placeholder="Type your answer here..."
                    />
                    <div className="flex gap-2">
                        <Button onClick={submit} disabled={loading || !answer}>
                            {loading ? 'Checking...' : 'Submit Answer'}
                        </Button>
                        <Button variant="ghost" onClick={() => { setAnswer(''); setResult(null); }}>
                            Reset
                        </Button>
                    </div>

                    {result && (
                        <div className="mt-3 p-3 rounded border bg-white/5">
                            <div className="mb-2"><strong>Score:</strong> {result.score}%</div>
                            <div className="mb-2"><strong>Similarity:</strong> {result.similarity}</div>
                            <div className="mb-2"><strong>Feedback:</strong>
                                <ul className="list-disc ml-5">
                                    {result.feedback.map((f, i) => <li key={i}>{f}</li>)}
                                </ul>
                            </div>
                            <div className="mb-2"><strong>Polished sample answer:</strong>
                                <div className="mt-1 p-2 rounded bg-gray-50 text-sm">{result.sample_answer}</div>
                            </div>
                        </div>
                    )}
                </div>
            )}
        </div>
    );
}
