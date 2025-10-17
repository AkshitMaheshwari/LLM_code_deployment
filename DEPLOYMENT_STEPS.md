# 🚀 Flask API Deployment - Step by Step Guide

## Option 1: ngrok (Fastest - Recommended for Testing)

### Step 1: Download ngrok
1. Go to https://ngrok.com/download
2. Download the Windows version
3. Extract `ngrok.exe` to a convenient location (e.g., `C:\ngrok\`)

### Step 2: Sign up for ngrok (Free)
1. Go to https://dashboard.ngrok.com/signup
2. Create a free account
3. Get your authtoken from https://dashboard.ngrok.com/get-started/your-authtoken

### Step 3: Configure ngrok
```powershell
# Add ngrok to your PATH or run from its directory
cd C:\path\to\ngrok

# Authenticate (one-time setup)
.\ngrok.exe config add-authtoken YOUR_AUTHTOKEN_HERE
```

### Step 4: Start Your Flask Server
```powershell
# In your project directory
cd C:\AI_ML\GEN_AI_Projects\LLM_Code
python app.py
```

### Step 5: Start ngrok (in a NEW terminal)
```powershell
# Start ngrok
ngrok http 8000
```

### Step 6: Get Your Public URL
You'll see something like:
```
Forwarding   https://abc123def456.ngrok-free.app -> http://localhost:8000
```

**Your API endpoint is:** `https://abc123def456.ngrok-free.app/api-endpoint`

✅ **Use this URL in your Google Form submission!**

---

## Option 2: Render.com (Free Cloud Hosting)

### Step 1: Prepare Your Project

1. Create a `Procfile` in your project root:
```
web: gunicorn app:app
```

2. Make sure `requirements.txt` is up to date

3. Push your code to GitHub

### Step 2: Deploy on Render

1. Go to https://render.com and sign up
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: llm-code-deployment
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Add Environment Variables:
   - `GITHUB_TOKEN`
   - `GITHUB_OWNER`
   - `SECRET`
   - `GROQ_KEY`
   - `HOST=0.0.0.0`
   - `PORT=10000`
6. Click "Create Web Service"

Your app will be live at: `https://llm-code-deployment.onrender.com`

---

## Option 3: Railway.app (Easy & Free)

### Step 1: Push to GitHub

```powershell
git init
git add .
git commit -m "Initial commit"
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

### Step 2: Deploy on Railway

1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway will auto-detect it's a Python app
6. Add environment variables in the dashboard:
   - `GITHUB_TOKEN`
   - `GITHUB_OWNER`
   - `SECRET`
   - `GROQ_KEY`
7. Railway will automatically deploy

Your app will be live at: `https://your-app.railway.app`

---

## Option 4: Heroku (Classic Choice)

### Step 1: Install Heroku CLI
Download from: https://devcenter.heroku.com/articles/heroku-cli

### Step 2: Create Required Files

**Procfile:**
```
web: gunicorn app:app
```

**runtime.txt:**
```
python-3.11.0
```

### Step 3: Deploy

```powershell
# Login
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set GITHUB_TOKEN=your_token
heroku config:set GITHUB_OWNER=your_username
heroku config:set SECRET=your_secret
heroku config:set GROQ_KEY=your_groq_key

# Deploy
git push heroku main

# Check logs
heroku logs --tail
```

Your app will be live at: `https://your-app-name.herokuapp.com`

---

## Option 5: PythonAnywhere (Simple & Free)

### Step 1: Sign Up
Go to https://www.pythonanywhere.com and create a free account

### Step 2: Upload Your Code
- Use the "Files" tab to upload your project files
- Or clone from GitHub

### Step 3: Create a Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose Flask
4. Configure WSGI file to point to your app
5. Set environment variables in web app settings
6. Reload the web app

Your app will be live at: `https://yourusername.pythonanywhere.com`

---

## 🎯 QUICK START - ngrok Method (RECOMMENDED)

This is the fastest way to get started for testing:

### 1. Download & Install ngrok
```powershell
# Download from https://ngrok.com/download
# Extract to C:\ngrok\
```

### 2. Start Flask Server
```powershell
python app.py
```

### 3. In a NEW PowerShell window:
```powershell
cd C:\ngrok
.\ngrok.exe http 8000
```

### 4. Copy the HTTPS URL from ngrok
Example: `https://abc123.ngrok-free.app`

### 5. Your API endpoint is:
```
https://abc123.ngrok-free.app/api-endpoint
```

### 6. Test it:
```powershell
curl https://abc123.ngrok-free.app/health
```

### 7. Submit to Google Form:
- **API Endpoint**: `https://abc123.ngrok-free.app/api-endpoint`
- **Secret**: Your SECRET from .env
- **GitHub Repo**: Your project repo URL
- **Email**: Your student email

---

## 📋 Pre-Deployment Checklist

- [ ] `.env` file configured with all keys
- [ ] Server runs locally without errors
- [ ] Health check returns 200 OK
- [ ] Test suite passes (`python test_project.py`)
- [ ] GitHub token has `repo` permissions
- [ ] Groq API key is valid
- [ ] SECRET is set and secure
- [ ] All dependencies in `requirements.txt`

---

## 🔍 Testing Your Deployed API

Once deployed, test with:

```powershell
# Health check
curl https://your-url.com/health

# Status check
curl https://your-url.com/status

# Full test
curl https://your-url.com/api-endpoint `
  -H "Content-Type: application/json" `
  -d '{
    "email": "test@example.com",
    "secret": "your_secret",
    "task": "test-deploy-001",
    "round": 1,
    "nonce": "test-123",
    "brief": "Create a simple hello world page",
    "checks": ["Page loads"],
    "evaluation_url": "https://httpbin.org/post",
    "attachments": []
  }'
```

---

## ⚠️ Important Notes

### Keep Server Running
- For ngrok: Keep both terminals open (Flask + ngrok)
- For cloud: Service stays running automatically

### ngrok Free Limitations
- URL changes when you restart ngrok
- 40 connections/minute limit
- Session expires after 2 hours (need to restart)

### For Production
- Use a paid service (Render, Railway, Heroku)
- Or keep ngrok Pro for persistent URLs

### Security
- Never expose your .env file
- Use HTTPS URLs only
- Keep API keys secure

---

## 🆘 Troubleshooting

### ngrok: "command not found"
```powershell
# Use full path
C:\ngrok\ngrok.exe http 8000
```

### Flask: "Address already in use"
```powershell
# Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Can't access deployed URL
- Check firewall settings
- Ensure Flask is running on 0.0.0.0, not 127.0.0.1
- Verify port is correct

### Environment variables not loaded
- For cloud: Set them in the platform dashboard
- For ngrok: They're loaded from your local .env

---

## 📞 Next Steps

1. ✅ Choose deployment method (ngrok recommended for quick start)
2. ✅ Deploy your API
3. ✅ Test the deployment
4. ✅ Submit to Google Form
5. ✅ Keep server running during evaluation period
6. ✅ Monitor logs for incoming requests

**You're almost done! Choose a deployment method and let's get your API live! 🚀**
