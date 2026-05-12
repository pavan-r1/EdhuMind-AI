# EduMind AI - Deployment Guide

## Prerequisites

- Git repository pushed to GitHub
- Accounts on Render/Railway (for backend)
- Account on Vercel (for frontend)
- MongoDB Atlas account

## Backend Deployment (Render)

### Step 1: Prepare Backend

1. Create `requirements.txt` with all dependencies ✅
2. Create `.env` file with environment variables
3. Create `render.yaml` configuration

### Step 2: Deploy on Render

1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click "New +"
3. Select "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name:** edumind-ai-backend
   - **Environment:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
   - **Plan:** Free (or paid for better uptime)

6. Add Environment Variables:
   - `MONGODB_URI` - Your MongoDB Atlas URI
   - `OPENAI_API_KEY` - OpenAI API key
   - `FLASK_ENV` - production
   - `SECRET_KEY` - Random secure key
   - `JWT_SECRET_KEY` - Random secure key

7. Deploy!

### Step 3: Update Frontend

After backend deployment, update frontend `.env`:
```
REACT_APP_API_URL=https://your-render-url.onrender.com/api
```

## Frontend Deployment (Vercel)

### Step 1: Prepare Frontend

1. Ensure `package.json` is configured ✅
2. Create `.env.production` with production URLs
3. Build locally: `npm run build`

### Step 2: Deploy on Vercel

1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click "New Project"
3. Import your GitHub repository
4. Configure:
   - **Framework:** React
   - **Root Directory:** frontend

5. Add Environment Variables:
   - `REACT_APP_API_URL=https://your-render-url.onrender.com/api`

6. Deploy!

Your site will be available at: `https://your-app.vercel.app`

## Alternative: Railway for Backend

1. Go to [Railway Dashboard](https://railway.app/dashboard)
2. Click "New Project" → "Deploy from GitHub"
3. Select your repository
4. Add environment variables
5. Deploy!

## Database Setup (MongoDB Atlas)

1. Create account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a cluster
3. Add database user
4. Get connection string
5. Add connection string to `MONGODB_URI`

## Continuous Deployment

Both Render and Vercel automatically deploy on push to main branch.

### Workflow:
1. Push code to GitHub
2. Vercel automatically builds and deploys frontend
3. Render automatically builds and deploys backend
4. Monitor deployments in respective dashboards

## Monitoring

### Vercel
- Check "Analytics" for performance metrics
- Monitor "Deployments" for build status

### Render
- Check logs in dashboard
- Monitor application metrics

## Troubleshooting

**Backend deployment fails**
- Check build command output
- Verify all dependencies in requirements.txt
- Check environment variables are set

**Frontend won't connect to backend**
- Verify REACT_APP_API_URL is correct
- Check CORS is enabled in backend
- Check backend is running

**Database connection issues**
- Verify MongoDB URI is correct
- Check IP is whitelisted in MongoDB Atlas
- Verify database user credentials

## Production Checklist

- [ ] Environment variables set
- [ ] Database backed up
- [ ] HTTPS enabled
- [ ] Security headers configured
- [ ] Rate limiting enabled
- [ ] Monitoring set up
- [ ] Error logging configured
- [ ] API keys rotated
- [ ] Database indexed

## Scaling

For production growth:

**Backend:**
- Upgrade Render plan
- Enable auto-scaling
- Add caching layer (Redis)
- Database optimization

**Frontend:**
- Vercel handles auto-scaling
- Edge functions for APIs
- Image optimization
- CDN distribution

**Database:**
- MongoDB Atlas clustering
- Read replicas
- Index optimization
