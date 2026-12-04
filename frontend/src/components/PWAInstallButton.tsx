
'use client';

import React from 'react';
import { Download } from 'lucide-react';
import { usePWAInstall } from '../hooks/usePWA';

export const PWAInstallButton: React.FC = () => {
  const { canInstall, isInstalled, isIOS, install } = usePWAInstall();

  if (isInstalled) return null;

  if (canInstall) {
    return (
      <button
        type="button"
        onClick={install}
        className="inline-flex items-center gap-2 px-4 py-2 text-sm font-medium text-white bg-slate-900 rounded-lg hover:bg-slate-800 transition-colors whitespace-nowrap shrink-0"
      >
        <Download className="w-4 h-4" />
        Install App
      </button>
    );
  }

  if (isIOS) {
    return (
      <span className="text-xs text-slate-500">
        On iPhone/iPad: tap Share, then “Add to Home Screen”
      </span>
    );
  }

  return (
    <span className="text-xs text-slate-500">
      Install available via your browser menu when supported
    </span>
  );
};
