# Complete RunBox Deployment Guide

## 🎯 Deployment Strategy

**Frontend**: Vercel (Next.js optimized)
**Backend API**: Railway.app (Free tier, Docker support)
**Database**: Railway PostgreSQL (included)
**Redis**: Railway Redis (included)

This setup gives you:
- ✅ Free hosting for both frontend and backend
- ✅ Automatic HTTPS
- ✅ Easy environment variable management
- ✅ Git-based deployments

---

## Part 1: Push to GitHub

### Step 1: Authenticate and Push

If password authentication failed, use a Personal Access Token:

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (all)
4. Copy the token
5. Use it as password when pushing:

```bash
cd /media/parsa-naderi/Backup/EternalProjects/RunBox
git push
# Username: ParsaNaderiDev
# Password: <paste your token>
```

---

## Part 2: Deploy Backend to Railway

### Step 1: Create Railway Account
1. Go to: https://railway.app
2. Sign up with GitHub
3. Verify your account

### Step 2: Create New Project
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Choose your `RunBox` repository
4. Railway will detect the monorepo

### Step 3: Add PostgreSQL Database
1. In your project, click "+ New"
2. Select "Database" → "Add PostgreSQL"
3. Railway will create a database and provide `DATABASE_URL`

### Step 4: Add Redis
1. Click "+ New" again
2. Select "Database" → "Add Redis"
3. Railway will provide `REDIS_URL`

### Step 5: Configure API Service
1. Click "+ New" → "GitHub Repo" → Select your repo
2. In service settings:
   - **Root Directory**: `RunBox/apps/api`
   - **Build Command**: (leave empty, uses Dockerfile)
   - **Start Command**: (leave empty, uses Dockerfile)

3. Add Environment Variables:
   ```
   RUNBOX_DATABASE_URL=${{Postgres.DATABASE_URL}}
   RUNBOX_REDIS_URL=${{Redis.REDIS_URL}}
   RUNBOX_JWT_SECRET_KEY=<generate-with-openssl-rand-base64-32>
   RUNBOX_BACKEND_CORS_ORIGINS=*
   ```
   
   Note: `${{Postgres.DATABASE_URL}}` will auto-reference the database

4. **Generate Settings**:
   - Click "Generate Domain" to get your API URL (e.g., `runbox-api-production.up.railway.app`)

### Step 6: Deploy
1. Click "Deploy"
2. Wait 3-5 minutes for first deployment
3. Check logs to ensure it's running
4. Visit `https://your-api-url.railway.app/healthz` to verify

---

## Part 3: Deploy Frontend to Vercel

### Step 1: Import to Vercel
1. Go to: https://vercel.com/new
2. Import your GitHub repository
3. Configure:
   - **Root Directory**: `RunBox/apps/web`
   - **Framework Preset**: Next.js (auto-detected)
   - **Build Command**: `pnpm build` (from vercel.json)
   - **Install Command**: `pnpm install --no-frozen-lockfile`

### Step 2: Environment Variables

Add these in Vercel:

```bash
# Your Railway API URL from Part 2, Step 5
NEXT_PUBLIC_API_BASE_URL=https://runbox-api-production.up.railway.app

# Will be your Vercel URL after first deploy
NEXTAUTH_URL=https://runbox-web.vercel.app

# Generate with: openssl rand -base64 32
NEXTAUTH_SECRET=<your-generated-secret>
```

### Step 3: Deploy
1. Click "Deploy"
2. Wait 2-3 minutes
3. Copy your Vercel URL (e.g., `runbox-web.vercel.app`)

### Step 4: Update CORS on Railway
1. Go back to Railway → Your API service
2. Update environment variable:
   ```
   RUNBOX_BACKEND_CORS_ORIGINS=https://runbox-web.vercel.app
   ```
3. Save and redeploy

---

## Part 4: Verification

### Test Backend
```bash
# Health check
curl https://your-api-url.railway.app/healthz

# Should return: {"status":"ok"}
```

### Test Frontend
1. Visit your Vercel URL: `https://runbox-web.vercel.app`
2. Navigate to the playground
3. Try running Python code:
   ```python
   print("Hello from RunBox!")
   ```
4. Check if execution works (requires backend to be fully running)

---

## Important Notes

### Runner Service
The Runner service (Celery worker) that executes Docker containers is **NOT** included in this deployment because:
- It requires Docker-in-Docker access
- Railway doesn't support this in their standard offering
- You'd need a dedicated VPS for this

**Current Setup**: API will queue jobs but won't execute them without the runner.

**To Enable Full Execution**:
1. Deploy runner on a VPS (DigitalOcean, Linode, etc.)
2. Or use Railway's "Bring your own Docker host" (requires paid plan)
3. Or switch backend to a platform that supports Docker (Render with paid plan)

### Alternative: Simplified Deployment Without Docker

If you want a simpler setup without container execution:

1. **Modify the API** to execute code directly in the backend (less secure)
2. **Use code execution APIs** like Judge0, Piston, or similar
3. **Deploy everything to Render** using the included `render.yaml`

---

## Troubleshooting

### Backend won't start
- Check Railway logs: Service → Logs
- Verify DATABASE_URL is connected
- Ensure Dockerfile is found in `RunBox/apps/api/`

### Frontend build fails
- Verify root directory is `RunBox/apps/web`
- Check environment variables are set
- Review Vercel build logs

### CORS errors
- Update `RUNBOX_BACKEND_CORS_ORIGINS` with exact Vercel URL
- Include `https://` prefix
- No trailing slash

### Code execution doesn't work
- This is expected without the Runner service
- Runner requires Docker access not available on free tiers
- See "Alternative" section above

---

## Cost Summary

- **Vercel**: Free tier (enough for personal projects)
- **Railway**: 
  - $5/month credit (free)
  - ~$1-2/month for API + DB (within free credit)
  - No credit card required initially
- **Total**: $0/month for basic deployment

---

## Next Steps After Deployment

1. **Custom Domain** (optional):
   - Add to Vercel: Settings → Domains
   - Update `NEXTAUTH_URL` after adding domain

2. **Database Migrations**:
   ```bash
   # SSH into Railway or run locally pointing to Railway DB
   alembic upgrade head
   ```

3. **Create Admin User**:
   - Use Railway's terminal or local script
   - Connect to deployed database

4. **Monitor**:
   - Railway: Built-in metrics and logs
   - Vercel: Analytics in dashboard

---

## Need Help?

- Railway Docs: https://docs.railway.app
- Vercel Docs: https://vercel.com/docs
- Check deployment logs for specific errors
