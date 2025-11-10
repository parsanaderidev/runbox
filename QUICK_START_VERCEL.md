# Quick Start: Deploy RunBox to Vercel

## ✅ Prerequisites Complete
All build issues have been fixed. The app is ready for deployment.

## 🚀 Deploy in 5 Steps

### Step 1: Generate Secret
```bash
openssl rand -base64 32
```
Copy the output - you'll need it for `NEXTAUTH_SECRET`

### Step 2: Push to GitHub
```bash
git add .
git commit -m "Prepare for Vercel deployment"
git push
```

### Step 3: Import to Vercel
1. Visit: https://vercel.com/new
2. Click "Import Git Repository"
3. Select your RunBox repository
4. **Root Directory**: `RunBox/apps/web`
5. Click "Continue"

### Step 4: Set Environment Variables
In Vercel's environment variables section, add:

| Variable | Example Value |
|----------|--------------|
| `NEXT_PUBLIC_API_BASE_URL` | `https://runbox-api.onrender.com` or leave empty for now |
| `NEXTAUTH_URL` | `https://your-app.vercel.app` |
| `NEXTAUTH_SECRET` | Output from Step 1 |

### Step 5: Deploy
Click "Deploy" and wait ~2 minutes for your first deployment.

## 🎉 Done!
Your app will be live at `https://your-project-name.vercel.app`

## 📱 What Works Without Backend?
- ✅ Homepage and UI
- ✅ Code editor (Monaco)
- ✅ Terminal display (xterm)
- ✅ Project browsing
- ❌ Code execution (needs backend API)

## 🔗 Deploy Backend Separately
To enable code execution, deploy the FastAPI backend on:
- **Render**: Use the included `render.yaml`
- **Railway**: Deploy from `RunBox/apps/api`
- **DigitalOcean App Platform**: Docker deployment

Then update `NEXT_PUBLIC_API_BASE_URL` in Vercel.

## 🆘 Issues?
See `RunBox/apps/web/VERCEL_DEPLOY.md` for detailed troubleshooting.
