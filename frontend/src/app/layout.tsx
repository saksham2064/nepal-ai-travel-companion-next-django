import type { Metadata } from 'next';
import localFont from 'next/font/local';
import './globals.css';

const bricolage = localFont({
  src: './fonts/bricolage-grotesque.woff2',
  weight: '400 700',
  style: 'normal',
  display: 'swap',
  variable: '--font-display',
});

const jakarta = localFont({
  src: './fonts/plus-jakarta-sans.woff2',
  weight: '400 700',
  style: 'normal',
  display: 'swap',
  variable: '--font-sans',
});

const jetbrains = localFont({
  src: './fonts/jetbrains-mono.woff2',
  weight: '400 600',
  style: 'normal',
  display: 'swap',
  variable: '--font-mono',
});

export const metadata: Metadata = {
  title: 'Nepal AI Travel Companion',
  description:
    'Intelligent travel discovery, trip planner, transparent cost estimator, live weather, and offline trail companion for Nepal.',
  manifest: '/manifest.json',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${bricolage.variable} ${jakarta.variable} ${jetbrains.variable}`}>
      <body className="antialiased bg-slate-50 text-slate-900">{children}</body>
    </html>
  );
}
