
import type { NextConfig } from 'next';
import path from 'path';

const djangoApiUrl = process.env.DJANGO_API_URL || 'http://localhost:8000';

const nextConfig: NextConfig = {
  outputFileTracingRoot: path.join(__dirname),
  images: {
    unoptimized: true,
  },
  async rewrites() {
    return [
      {
        source: '/api/v1/:path*',
        destination: `${djangoApiUrl.replace(/\/$/, '')}/api/v1/:path*`,
      },
    ];
  },
};

export default nextConfig;
