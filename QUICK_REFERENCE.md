# 🚀 QUICK REFERENCE CARD

## Start Server
```powershell
python app.py
```
→ Server at `http://0.0.0.0:8000`

## Test Locally
```powershell
python test_project.py
```

## Make Public (Choose One)

### ngrok (Fastest)
```powershell
ngrok http 8000
```
→ Get URL: `https://abc123.ngrok.io`

### Heroku
```powershell
heroku create your-app
git push heroku main
```

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api-endpoint` | POST | Main endpoint (Round 1 & 2) |
| `/health` | GET | Health check |
| `/status` | GET | Status & tracked repos |

## Request Format

```json
{
  "email": "student@example.com",
  "secret": "your_secret",
  "task": "task-id",
  "round": 1,
  "nonce": "unique-id",
  "brief": "Create...",
  "checks": ["check1"],
  "evaluation_url": "https://...",
  "attachments": []
}
```

## Environment Variables (.env)

```env
GITHUB_TOKEN=ghp_xxxxx
GITHUB_OWNER=YourUsername
SECRET=your_secret
GROQ_KEY=gsk_xxxxx
HOST=0.0.0.0
PORT=8000
```

## Testing Commands

```powershell
# Health check
curl http://localhost:8000/health

# Status
curl http://localhost:8000/status

# Round 1 test
curl http://localhost:8000/api-endpoint `
  -H "Content-Type: application/json" `
  -d @test_request.json
```

## What Gets Created (Round 1)

- ✅ GitHub Repository (public)
- ✅ index.html
- ✅ script.js
- ✅ style.css
- ✅ README.md (professional)
- ✅ LICENSE (MIT)
- ✅ GitHub Pages enabled

## Troubleshooting

| Error | Solution |
|-------|----------|
| "Invalid secret" | Check SECRET in .env |
| "GROQ_KEY not set" | Add GROQ_KEY to .env |
| "Repo exists" | Delete old repo or use new task ID |
| "Rate limit" | Wait 1 hour or use different token |

## Submission Checklist

- [ ] Server running
- [ ] Public URL obtained
- [ ] Tested with test_project.py
- [ ] .env configured
- [ ] GitHub token valid
- [ ] Groq API key valid
- [ ] SECRET set
- [ ] Form submitted

## Files Created by Me

| File | Purpose |
|------|---------|
| `app.py` | Main Flask server |
| `llm_groq.py` | LLM integration |
| `github_utils.py` | GitHub API helper |
| `test_project.py` | Test suite |
| `README.md` | Documentation |
| `DEPLOYMENT.md` | Deployment guide |
| `PROJECT_SUMMARY.md` | This summary |
| `.gitignore` | Git ignore rules |

## Key Features

✅ Round 1: Build & Deploy
✅ Round 2: Modify & Redeploy
✅ Auto README & LICENSE
✅ GitHub Pages deployment
✅ Exponential backoff retry
✅ Secret verification
✅ Comprehensive logging
✅ Error handling

## Contact

Need help? Check:
1. README.md - Full documentation
2. DEPLOYMENT.md - Deployment guide
3. PROJECT_SUMMARY.md - Overview
4. Logs - Error messages

## Success Indicators

✅ Health check returns 200
✅ Status shows tracked repos
✅ Test suite passes
✅ GitHub repo created
✅ GitHub Pages live
✅ Evaluation notified

---
**Ready to Submit!** 🎉
