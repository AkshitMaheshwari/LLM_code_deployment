# LLM Code Deployment Project

This project implements an automated application generation and deployment system using Large Language Models (LLMs) and GitHub Pages.

## 🎯 Project Overview

The system receives requests to build web applications, uses LLMs (Groq) to generate code, deploys to GitHub Pages, and handles subsequent modification requests.

### Features

- ✅ **Round 1 (Build)**: Generate and deploy new applications
- ✅ **Round 2 (Revise)**: Modify existing applications
- ✅ **GitHub Integration**: Automatic repo creation and GitHub Pages deployment
- ✅ **MIT License**: Automatically adds MIT LICENSE to all projects
- ✅ **Professional README**: Generates comprehensive documentation
- ✅ **Exponential Backoff**: Retry logic for evaluation endpoints (1s, 2s, 4s, 8s...)
- ✅ **Secret Verification**: Secure request validation

## 🚀 Setup Instructions

### 1. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root with:

```env
# GitHub Configuration
GITHUB_TOKEN=your_github_personal_access_token
GITHUB_OWNER=your_github_username

# Secret for request verification
SECRET=your_secret_key

# Groq API Key
GROQ_KEY=your_groq_api_key

# Server Configuration (optional)
HOST=0.0.0.0
PORT=8000
```

#### Getting GitHub Personal Access Token:
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Select scopes: `repo` (full control), `admin:repo_hook`
4. Copy the token to your `.env` file

#### Getting Groq API Key:
1. Visit [https://console.groq.com](https://console.groq.com)
2. Create an account and generate an API key
3. Copy the key to your `.env` file

### 3. Run the Server

```powershell
python app.py
```

The server will start at `http://0.0.0.0:8000`

## 📡 API Endpoints

### Main Endpoint: `/api-endpoint` (POST)

Handles both Round 1 (build) and Round 2 (revise) requests.

#### Request Format

```json
{
  "email": "student@example.com",
  "secret": "your_secret_key",
  "task": "captcha-solver-abc123",
  "round": 1,
  "nonce": "ab12-cd34-ef56",
  "brief": "Create a captcha solver that handles ?url=https://.../image.png",
  "checks": [
    "Repo has MIT license",
    "README.md is professional",
    "Page displays captcha URL passed at ?url=...",
    "Page displays solved captcha text within 15 seconds"
  ],
  "evaluation_url": "https://example.com/notify",
  "attachments": [
    {
      "name": "sample.png",
      "url": "data:image/png;base64,iVBORw..."
    }
  ]
}
```

#### Response (200 OK)

```json
{
  "status": "accepted",
  "message": "Processing task captcha-solver-abc123 round 1",
  "task": "captcha-solver-abc123",
  "round": 1
}
```

### Health Check: `/health` (GET)

```json
{
  "status": "healthy",
  "timestamp": 1728950400.0,
  "github_owner": "your_username",
  "repos_tracked": 5
}
```

### Status: `/status` (GET)

```json
{
  "status": "active",
  "github_owner": "your_username",
  "tracked_tasks": ["task-1", "task-2", "task-3"],
  "total_repos": 3
}
```

## 🔄 Workflow

### Round 1: Build and Deploy

1. **Receive Request**: Validate secret and required fields
2. **Generate Code**: Use Groq LLM to generate `index.html`, `script.js`, `style.css`
3. **Add Documentation**: Generate `README.md` and `LICENSE` (MIT)
4. **Create Repo**: Create public GitHub repository with unique name
5. **Deploy Files**: Push all files to the repository
6. **Enable GitHub Pages**: Activate GitHub Pages for the repo
7. **Notify Evaluator**: POST repo details to evaluation URL with exponential backoff

#### Evaluation Payload (Round 1)

```json
{
  "email": "student@example.com",
  "task": "captcha-solver-abc123",
  "round": 1,
  "nonce": "ab12-cd34-ef56",
  "repo_url": "https://github.com/username/repo",
  "commit_sha": "abc123def456",
  "pages_url": "https://username.github.io/repo/"
}
```

### Round 2: Modify and Redeploy

1. **Receive Request**: Validate secret and retrieve existing repo info
2. **Modify Code**: Use Groq LLM to update application based on new brief
3. **Update Documentation**: Regenerate `README.md` with new requirements
4. **Update Repo**: Push modified files to existing repository
5. **Redeploy**: GitHub Pages automatically redeploys
6. **Notify Evaluator**: POST updated repo details to evaluation URL

## 🧪 Testing

### Test with cURL

#### Round 1 Test

```powershell
curl http://localhost:8000/api-endpoint `
  -H "Content-Type: application/json" `
  -d '{
    "email": "test@example.com",
    "secret": "your_secret_key",
    "task": "test-task-001",
    "round": 1,
    "nonce": "test-nonce-123",
    "brief": "Create a simple hello world page with Bootstrap",
    "checks": ["Has Bootstrap", "Displays Hello World"],
    "evaluation_url": "https://httpbin.org/post",
    "attachments": []
  }'
```

#### Round 2 Test

```powershell
curl http://localhost:8000/api-endpoint `
  -H "Content-Type: application/json" `
  -d '{
    "email": "test@example.com",
    "secret": "your_secret_key",
    "task": "test-task-001",
    "round": 2,
    "nonce": "test-nonce-456",
    "brief": "Add a button that shows an alert when clicked",
    "checks": ["Has button", "Shows alert on click"],
    "evaluation_url": "https://httpbin.org/post",
    "attachments": []
  }'
```

#### Health Check

```powershell
curl http://localhost:8000/health
```

## 📁 Project Structure

```
LLM_Code/
├── app.py                          # Main Flask application
├── llm_groq.py                     # Groq LLM integration
├── github_utils.py                 # GitHub API helper
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables (not in git)
├── test.py                         # API test script
├── tokenization_test.py            # Token counting utility
├── openai_structured_request.json  # OpenAI structured output example
└── README.md                       # This file
```

## 🛠️ Technologies Used

- **Flask**: Web framework for API endpoints
- **Groq**: LLM provider for code generation
- **PyGithub**: GitHub API integration
- **python-dotenv**: Environment variable management
- **Requests**: HTTP client for API calls

## 📝 Generated Files

Each deployed project includes:

- **index.html**: Main HTML structure
- **script.js**: Client-side JavaScript
- **style.css**: Styling
- **README.md**: Professional documentation with:
  - Summary
  - Setup instructions
  - Usage guide
  - Code explanation
  - Evaluation checks
  - MIT License text
- **LICENSE**: MIT License file

## ⚠️ Important Notes

### Security

- **Never commit `.env` file** to version control
- **Keep your GitHub token secure** - it has full repo access
- **Use a strong SECRET** for request verification
- **Validate all inputs** before processing

### GitHub Rate Limits

- GitHub API has rate limits (5000 requests/hour for authenticated users)
- Implement request throttling for high-volume usage

### Evaluation Timeouts

- System attempts to notify evaluation endpoint within 10 minutes
- Uses exponential backoff: 1s, 2s, 4s, 8s, 16s (max 5 retries)

### GitHub Pages Deployment

- GitHub Pages may take 1-2 minutes to become available after enabling
- System waits 5 seconds before notifying evaluation endpoint
- Adjust timing if needed in production

## 🔧 Deployment Options

### Local Development

```powershell
python app.py
```

### Production with Gunicorn

```powershell
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Using ngrok for Public Testing

```powershell
ngrok http 8000
```

Then use the ngrok URL as your API endpoint.

## 🐛 Troubleshooting

### "Invalid secret" Error

- Check that the `SECRET` in your `.env` matches the request payload
- Ensure `.env` is being loaded (check with `print(os.getenv('SECRET'))`)

### "GROQ_KEY not set" Error

- Verify `GROQ_KEY` is in your `.env` file
- Make sure `python-dotenv` is installed
- Check that `load_dotenv()` is called before accessing the key

### GitHub API Errors

- Verify your `GITHUB_TOKEN` has correct permissions (`repo` scope)
- Check if you've hit GitHub API rate limits
- Ensure `GITHUB_OWNER` matches your GitHub username exactly

### Repo Already Exists

- The system uses task ID as repo name
- If testing repeatedly, delete old repos or use unique task IDs

## 📊 Monitoring

The system logs all operations to console:

- `[INFO]`: Normal operation messages
- `[WARN]`: Warnings (non-fatal issues)
- `[ERROR]`: Error messages
- `[SUCCESS]`: Successful operations

## 📄 License

This project is released under the MIT License.

## 👤 Author

Developed for the LLM Code Deployment course project.

---

**Need Help?** Check the troubleshooting section or review the logs for detailed error messages.
