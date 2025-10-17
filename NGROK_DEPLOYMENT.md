# 🚀 QUICK DEPLOYMENT WITH NGROK

## ✅ Your Flask server is ready to deploy!

### Step 1: Start Your Flask Server

Open a PowerShell terminal and run:
```powershell
cd C:\AI_ML\GEN_AI_Projects\LLM_Code
python app.py
```

Keep this terminal open! You should see:
```
[INFO] Starting LLM Code Deployment Server
[INFO] GitHub Owner: AkshitMaheshwari
[INFO] Endpoint: http://0.0.0.0:8000/api-endpoint
 * Running on http://127.0.0.1:8000
```

---

### Step 2: Download and Setup ngrok

#### Download:
1. Go to: **https://ngrok.com/download**
2. Download the Windows version (zip file)
3. Extract `ngrok.exe` to a folder (e.g., `C:\ngrok\`)

#### Sign Up (Free):
1. Go to: **https://dashboard.ngrok.com/signup**
2. Create a free account
3. Get your authtoken from: **https://dashboard.ngrok.com/get-started/your-authtoken**

#### Configure (One-time):
Open a **NEW** PowerShell terminal:
```powershell
cd C:\ngrok
.\ngrok.exe config add-authtoken YOUR_AUTH_TOKEN_HERE
```

---

### Step 3: Start ngrok

In the **SAME** PowerShell terminal (where you ran the config command):
```powershell
.\ngrok.exe http 8000
```

You'll see something like this:
```
ngrok

Session Status                online
Account                       Your Name (Plan: Free)
Version                       3.x.x
Region                        United States (us)
Latency                       -
Web Interface                 http://127.0.0.1:4040
Forwarding                    https://abc123def456.ngrok-free.app -> http://localhost:8000

Connections                   ttl     opn     rt1     rt5     p50     p90
                             0       0       0.00    0.00    0.00    0.00
```

---

### Step 4: Copy Your Public URL

✅ **Your public URL is the HTTPS one!**

Example: `https://abc123def456.ngrok-free.app`

Your API endpoint is:
```
https://abc123def456.ngrok-free.app/api-endpoint
```

---

### Step 5: Test Your Deployment

Open a **THIRD** PowerShell terminal and test:

```powershell
# Test health endpoint
curl https://your-ngrok-url.ngrok-free.app/health
```

You should get:
```json
{
  "status": "healthy",
  "timestamp": 1728950400.0,
  "github_owner": "AkshitMaheshwari",
  "repos_tracked": 0
}
```

---

### Step 6: Submit to Google Form

Submit these details:

1. **API Endpoint URL**: `https://your-ngrok-url.ngrok-free.app/api-endpoint`
2. **Secret**: `akshit#2002` (from your .env file)
3. **GitHub Repo URL**: Your project repository
4. **Email**: Your student email

---

## ⚠️ IMPORTANT NOTES

### Keep Both Terminals Open!
- Terminal 1: Flask server (python app.py)
- Terminal 2: ngrok (ngrok http 8000)

Both must stay running during evaluation!

### ngrok Free Limitations
- ✅ Free forever
- ⚠️ URL changes when you restart ngrok
- ⚠️ 40 connections/minute
- ⚠️ Session expires after 2 hours (just restart ngrok)

### If Your URL Changes
If you restart ngrok, you'll get a new URL. You'll need to:
1. Update your Google Form submission (if possible)
2. Or inform your instructor of the new URL

---

## 🔧 Troubleshooting

### "ngrok not found"
Solution: Use full path
```powershell
C:\ngrok\ngrok.exe http 8000
```

### "Port 8000 in use"
Solution: Kill the process and restart
```powershell
netstat -ano | findstr :8000
taskkill /PID <PID> /F
python app.py
```

### "Connection refused"
Solution: Make sure Flask is running first before starting ngrok

### Can't access the URL
Solution: 
- Check both terminals are still running
- Try the HTTP URL if HTTPS doesn't work (though use HTTPS for submission)
- Check if ngrok session expired (restart if needed)

---

## 📊 Monitor Your Deployment

### View ngrok Dashboard
Open in browser: **http://127.0.0.1:4040**

This shows:
- All incoming requests
- Request/response details
- Useful for debugging!

### View Flask Logs
Check the terminal where Flask is running to see:
- Incoming requests
- Processing status
- Any errors

---

## ✅ Deployment Checklist

Before submitting:

- [ ] Flask server is running (Terminal 1)
- [ ] ngrok is running (Terminal 2)
- [ ] Health check returns 200 OK
- [ ] Public URL is accessible
- [ ] ngrok dashboard shows connections (http://127.0.0.1:4040)
- [ ] URL copied correctly (with https://)
- [ ] SECRET matches your .env file
- [ ] Ready to submit to Google Form

---

## 🎉 You're Ready!

Once both terminals are running and you've tested the health endpoint, you're ready to submit!

**Your API is now publicly accessible at:**
```
https://your-unique-url.ngrok-free.app/api-endpoint
```

Keep both terminals open until the evaluation is complete!

Good luck! 🚀

---

## Alternative: Cloud Deployment

If you prefer a permanent URL that doesn't require keeping your computer on, check out:
- **DEPLOYMENT_STEPS.md** - Detailed cloud deployment options
- Render.com (free, permanent URL)
- Railway.app (free, permanent URL)
- Heroku (paid, but reliable)
