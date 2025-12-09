'use client';

import React, { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, FileText, X, CheckCircle } from 'lucide-react';
import { cn } from '@/lib/utils';

interface FileUploadProps {
    onFileSelect: (file: File) => void;
    selectedFile?: File | null;
    accept?: Record<string, string[]>;
    maxSize?: number;
}

export default function FileUpload({
    onFileSelect,
    selectedFile,
    accept = {
        'application/pdf': ['.pdf'],
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
        'application/msword': ['.doc'],
    },
    maxSize = 10 * 1024 * 1024, // 10MB
}: FileUploadProps) {
    const [error, setError] = useState<string | null>(null);

    const onDrop = useCallback(
        (acceptedFiles: File[], rejectedFiles: any[]) => {
            setError(null);

            if (rejectedFiles.length > 0) {
                const rejection = rejectedFiles[0];
                if (rejection.errors[0]?.code === 'file-too-large') {
                    setError('File is too large. Maximum size is 10MB.');
                } else if (rejection.errors[0]?.code === 'file-invalid-type') {
                    setError('Invalid file type. Please upload PDF or DOCX files only.');
                } else {
                    setError('Error uploading file. Please try again.');
                }
                return;
            }

            if (acceptedFiles.length > 0) {
                onFileSelect(acceptedFiles[0]);
            }
        },
        [onFileSelect]
    );

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop,
        accept,
        maxSize,
        multiple: false,
    });

    const removeFile = (e: React.MouseEvent) => {
        e.stopPropagation();
        onFileSelect(null as any);
        setError(null);
    };

    return (
        <div className="w-full">
            <div
                {...getRootProps()}
                className={cn(
                    'relative border-2 border-dashed rounded-lg p-8 transition-all cursor-pointer',
                    'hover:border-purple-400 hover:bg-purple-50/50 dark:hover:bg-purple-900/10',
                    isDragActive && 'border-purple-500 bg-purple-50 dark:bg-purple-900/20',
                    selectedFile && 'border-green-500 bg-green-50 dark:bg-green-900/20',
                    error && 'border-red-500 bg-red-50 dark:bg-red-900/20',
                    !selectedFile && !error && 'border-gray-300 dark:border-gray-700'
                )}
            >
                <input {...getInputProps()} />

                <div className="flex flex-col items-center justify-center text-center space-y-4">
                    {!selectedFile ? (
                        <>
                            <div className={cn(
                                'w-16 h-16 rounded-full flex items-center justify-center',
                                isDragActive ? 'bg-purple-100 dark:bg-purple-900/30' : 'bg-gray-100 dark:bg-gray-800'
                            )}>
                                <Upload className={cn(
                                    'w-8 h-8',
                                    isDragActive ? 'text-purple-600 dark:text-purple-400' : 'text-gray-500 dark:text-gray-400'
                                )} />
                            </div>

                            <div>
                                <p className="text-lg font-semibold mb-1">
                                    {isDragActive ? 'Drop your resume here' : 'Upload your resume'}
                                </p>
                                <p className="text-sm text-gray-500 dark:text-gray-400">
                                    Drag and drop or click to browse
                                </p>
                                <p className="text-xs text-gray-400 dark:text-gray-500 mt-2">
                                    Supports PDF and DOCX (Max 10MB)
                                </p>
                            </div>
                        </>
                    ) : (
                        <>
                            <div className="w-16 h-16 rounded-full bg-green-100 dark:bg-green-900/30 flex items-center justify-center">
                                <CheckCircle className="w-8 h-8 text-green-600 dark:text-green-400" />
                            </div>

                            <div className="flex items-center gap-3">
                                <FileText className="w-5 h-5 text-green-600 dark:text-green-400" />
                                <div className="text-left">
                                    <p className="font-medium">{selectedFile.name}</p>
                                    <p className="text-xs text-gray-500">
                                        {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
                                    </p>
                                </div>
                                <button
                                    onClick={removeFile}
                                    className="ml-4 p-1 hover:bg-red-100 dark:hover:bg-red-900/30 rounded-full transition-colors"
                                >
                                    <X className="w-5 h-5 text-red-600 dark:text-red-400" />
                                </button>
                            </div>
                        </>
                    )}
                </div>
            </div>

            {error && (
                <p className="text-sm text-red-600 dark:text-red-400 mt-2 flex items-center gap-2">
                    <X className="w-4 h-4" />
                    {error}
                </p>
            )}
        </div>
    );
}
