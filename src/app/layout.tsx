import type { Metadata } from 'next';
import './globals.css';
import { Shell } from '@/components/Shell';
export const metadata: Metadata = { title: 'RAG Academy | Learn to build grounded AI', description: 'An interactive learning platform for Retrieval-Augmented Generation.' };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body><Shell>{children}</Shell></body></html>; }
