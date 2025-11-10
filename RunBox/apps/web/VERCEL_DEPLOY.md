# Deploying RunBox Web to Vercel

## Build Fixes Applied

The following fixes were made to ensure the app builds successfully on Vercel:

1. **Fixed TypeScript error in `terminal-view.tsx`**: Changed overly strict type casting to `any` for the globalThis polyfill
2. **Fixed xterm CSS import**: Moved the xterm CSS import from dynamic import to `globals.css`
3. **Fixed useSearchParams warning**: Wrapped the component using `useSearchParams()` in a Suspense boundary

## Prerequisites

1. A Vercel account (sign up at https://vercel.com)
2. Your repository pushed to GitHub, GitLab, or Bitbucket
3. Access to set environment variables in Vercel

## Deployment Steps

### 1. Import Project to Vercel

1. Go to https://vercel.com/new
2. Import your Git repository
3. Select the `RunBox/apps/web` directory as the root directory
4. Framework Preset: Next.js (should be auto-detected)

### 2. Configure Build Settings

Vercel should auto-detect the following settings from `vercel.json`:
- **Build Command**: `pnpm build`
- **Install Command**: `pnpm install --no-frozen-lockfile`
- **Output Directory**: `.next` (default)

### 3. Set Environment Variables

In the Vercel project settings, add the following environment variables:

#### Required Variables:

```
NEXT_PUBLIC_API_BASE_URL=https://your-api-domain.com
NEXTAUTH_URL=https://your-vercel-app.vercel.app
NEXTAUTH_SECRET=your-secret-key-here
```

#### Generate NEXTAUTH_SECRET:

You can generate a secure secret with:
```bash
openssl rand -base64 32
```

#### Optional Variables:

```
NEXTAUTH_SESSION_TOKEN_CACHE=database
```

### 4. Deploy

Click "Deploy" and Vercel will build and deploy your application.

### 5. Post-Deployment

After the first deployment:

1. **Update API CORS**: Update your FastAPI backend's `RUNBOX_BACKEND_CORS_ORIGINS` to include your Vercel URL
2. **Update NEXTAUTH_URL**: If you get a custom domain, update this environment variable
3. **Test the application**: Visit your Vercel URL and test the playground functionality

## Important Notes

### API Integration

The frontend expects the API to be available at `NEXT_PUBLIC_API_BASE_URL`. Options:

1. **Separate API deployment**: Deploy the FastAPI backend separately (e.g., on Render, Railway, or DigitalOcean) and set the URL
2. **Mock mode**: Without a backend, the playground will attempt to call the API but will fail gracefully
3. **Vercel Serverless Functions**: NOT recommended for this app as it requires Docker containers

### Static Generation

The app uses Next.js 14 with App Router. Most pages are statically generated, but some routes (like `/projects/[slug]`) are server-rendered on demand.

### Monaco Editor and Xterm

These heavy dependencies are dynamically imported to reduce initial bundle size. They load on-demand when the playground component mounts.

## Troubleshooting

### Build Fails with "useSearchParams" Error

This has been fixed by wrapping the component in a Suspense boundary. If you see this error again, ensure `playground-shell.tsx` has the Suspense wrapper.

### CSS Not Loading for Terminal

The xterm CSS is now imported in `globals.css`. If terminal styling is missing, verify the import is present:
```css
@import 'xterm/css/xterm.css';
```

### Environment Variables Not Working

- Ensure `NEXT_PUBLIC_` prefix for client-side variables
- Redeploy after adding/changing environment variables
- Check Vercel deployment logs for any errors

## Local Testing Before Deploy

Always test the production build locally before deploying:

```bash
cd RunBox/apps/web
pnpm build
pnpm start
```

Visit http://localhost:3000 to verify everything works.
