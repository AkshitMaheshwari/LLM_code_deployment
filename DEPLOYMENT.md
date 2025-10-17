# Deployment Guide

## Quick Start

### 1. Environment Setup

Ensure your `.env` file is configured:

```env
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GITHUB_OWNER=YourGitHubUsername
SECRET=your_secret_key_here
GROQ_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
HOST=0.0.0.0
PORT=8000
```

### 2. Install Dependencies

```powershell
# Activate virtual environment
.\myenv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt
```

### 3. Start the Server

```powershell
python app.py
```

Server will start at: `http://0.0.0.0:8000`

## Testing Locally

### Run Test Suite

```powershell
python test_project.py
```

This will test:
- ✅ Health check endpoint
- ✅ Status endpoint  
- ✅ Secret validation
- ✅ Field validation
- ✅ Round 1 (build and deploy)
- ✅ Round 2 (modify and redeploy)

### Manual Testing with cURL

```powershell
# Health check
curl http://localhost:8000/health

# Status check
curl http://localhost:8000/status

# Round 1 request
curl http://localhost:8000/api-endpoint `
  -H "Content-Type: application/json" `
  -d '{
    "email": "your@email.com",
    "secret": "your_secret",
    "task": "my-test-app-001",
    "round": 1,
    "nonce": "abc-123",
    "brief": "Create a Bootstrap calculator app",
    "checks": ["Has Bootstrap", "Has calculator buttons"],
    "evaluation_url": "https://httpbin.org/post",
    "attachments": []
  }'
```

## Public Deployment Options

### Option 1: ngrok (Quick Testing)

Perfect for temporary public testing:

```powershell
# Install ngrok
# Download from https://ngrok.com/download

# Expose local server
ngrok http 8000
```

You'll get a public URL like: `https://abc123.ngrok.io`

**Use this URL in your Google Form submission!**

### Option 2: Heroku (Production)

1. **Create `Procfile`**:
```
web: gunicorn app:app
```

2. **Create `runtime.txt`**:
```
python-3.11.0
```

3. **Deploy**:
```powershell
heroku login
heroku create your-app-name
git push heroku main
heroku config:set GITHUB_TOKEN=your_token
heroku config:set GITHUB_OWNER=your_username
heroku config:set SECRET=your_secret
heroku config:set GROQ_KEY=your_groq_key
```

### Option 3: Railway

1. Go to [railway.app](https://railway.app)
2. Connect your GitHub repo
3. Add environment variables in Railway dashboard
4. Deploy automatically

### Option 4: Render

1. Go to [render.com](https://render.com)
2. Create a new Web Service
3. Connect your GitHub repo
4. Add environment variables
5. Deploy

### Option 5: AWS EC2 / DigitalOcean

For full control:

```bash
# On your server
git clone your-repo
cd your-repo
pip install -r requirements.txt

# Use gunicorn for production
gunicorn -w 4 -b 0.0.0.0:8000 app:app

# Or use systemd service for auto-restart
```

## Submission Checklist

Before submitting to the Google Form:

- [ ] `.env` file is configured with valid tokens
- [ ] Server is running and accessible
- [ ] Health check returns 200 OK
- [ ] You have a public URL (ngrok or deployed)
- [ ] SECRET is set and secure
- [ ] GitHub token has `repo` permissions
- [ ] Groq API key is valid
- [ ] Tested with `test_project.py`
- [ ] Verified Round 1 creates repo successfully
- [ ] Verified GitHub Pages is enabled
- [ ] Verified Round 2 updates existing repo

## Google Form Submission

Submit these details:

1. **API Endpoint URL**: `https://your-domain.com/api-endpoint`
2. **Secret**: The SECRET value from your `.env`
3. **GitHub Repo URL**: Your project repository (this repo)
4. **Email**: Your student email

## Monitoring & Debugging

### View Logs

All operations are logged to console with prefixes:
- `[INFO]`: Normal operations
- `[WARN]`: Warnings
- `[ERROR]`: Errors
- `[SUCCESS]`: Successful operations

### Common Issues

**"Invalid secret" Error**
```
Solution: Check SECRET in .env matches the request
```

**"Repository already exists"**
```
Solution: Delete old test repos or use unique task IDs
```

**"GROQ_KEY not set"**
```
Solution: Verify GROQ_KEY is in .env and load_dotenv() is called
```

**GitHub API Rate Limit**
```
Solution: Wait 1 hour or use a different GitHub token
```

**GitHub Pages not accessible**
```
Solution: Wait 1-2 minutes for GitHub to deploy, check repo settings
```

### Health Check Response

Healthy server returns:
```json
{
  "status": "healthy",
  "timestamp": 1728950400.0,
  "github_owner": "YourUsername",
  "repos_tracked": 0
}
```

## Production Recommendations

1. **Use a process manager** (PM2, systemd, supervisor)
2. **Enable HTTPS** (Let's Encrypt, Cloudflare)
3. **Add request logging** (to file or logging service)
4. **Implement rate limiting** (Flask-Limiter)
5. **Use a production WSGI server** (gunicorn, waitress)
6. **Set up monitoring** (UptimeRobot, Pingdom)
7. **Use environment-specific configs**
8. **Implement proper error handling**
9. **Add request timeout handling**
10. **Use a task queue** (Celery, RQ) for async processing

## Security Best Practices

1. **Never commit `.env` to git**
   - Already in `.gitignore`

2. **Rotate secrets regularly**
   - GitHub token
   - API keys
   - SECRET value

3. **Use HTTPS in production**
   - Prevents man-in-the-middle attacks

4. **Validate all inputs**
   - Already implemented in code

5. **Limit GitHub token permissions**
   - Only grant necessary scopes

6. **Monitor API usage**
   - Check GitHub API rate limits
   - Monitor Groq API usage

## Performance Optimization

1. **Use Redis for repos_database**
   - Persist data between restarts
   - Share data across workers

2. **Implement caching**
   - Cache GitHub API responses
   - Cache LLM responses for similar requests

3. **Use async processing**
   - Celery or RQ for background tasks
   - Return response immediately
   - Process in background

4. **Optimize LLM prompts**
   - Reduce token usage
   - Improve response quality

## Support & Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **GitHub API Docs**: https://docs.github.com/en/rest
- **Groq API Docs**: https://console.groq.com/docs
- **ngrok Documentation**: https://ngrok.com/docs

## Next Steps

1. ✅ Complete local testing
2. ✅ Deploy to public URL
3. ✅ Submit to Google Form
4. ✅ Wait for instructor's Round 1 request
5. ✅ Monitor logs for incoming requests
6. ✅ Verify Round 1 deployment
7. ✅ Wait for Round 2 request
8. ✅ Verify Round 2 modifications
9. ✅ Check evaluation results after deadline

Good luck! 🚀
