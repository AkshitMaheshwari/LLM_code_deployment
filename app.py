import os
import json
import base64
import uuid
import time
import tempfile
import requests
from pathlib import Path
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from llm_groq import groq_generate_project, groq_modify_project
from github_utils import GithubHelper

load_dotenv()

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
GITHUB_OWNER = os.environ.get("GITHUB_OWNER")
SECRET = os.environ.get("SECRET")
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", 8000))

if not all([GITHUB_TOKEN, GITHUB_OWNER, SECRET]):
    raise RuntimeError("Set GITHUB_TOKEN, GITHUB_OWNER, and SECRET in environment")

app = Flask(__name__)
gh = GithubHelper(GITHUB_TOKEN, GITHUB_OWNER)

# Store repo information for round 2 updates
repos_database = {}


def _save_attachments(attachments, dirpath: Path):
    """Decode and save attachments (data URIs) to disk."""
    saved = []
    for att in attachments or []:
        name = att.get("name")
        url = att.get("url")
        if not name or not url:
            continue
        if url.startswith("data:"):
            header, b64 = url.split(",", 1)
            data = base64.b64decode(b64)
            p = dirpath / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            saved.append(str(p))
    return saved


def notify_evaluation(evaluation_url: str, payload: dict, max_retries=5):
    """
    POST to the evaluation URL with exponential backoff retry logic.
    Retries with delays: 1s, 2s, 4s, 8s, etc.
    """
    delay = 1
    for attempt in range(max_retries):
        try:
            r = requests.post(
                evaluation_url,
                headers={"Content-Type": "application/json"},
                json=payload,
                timeout=30,
            )
            if r.status_code == 200:
                print(f"[SUCCESS] Notified evaluation endpoint: {evaluation_url}")
                return {"success": True, "status_code": r.status_code}
            else:
                print(f"[WARN] Evaluation endpoint returned {r.status_code}: {r.text}")
        except Exception as e:
            print(f"[ERROR] Attempt {attempt + 1} failed: {e}")

        if attempt < max_retries - 1:
            time.sleep(delay)
            delay *= 2

    return {"success": False, "error": "Max retries exceeded"}


def generate_readme(task: str, brief: str, checks: list) -> str:
    """Generate a comprehensive README.md file."""
    return f"""# {task}

## Summary
This project is a static web application generated to fulfill the requirements specified in the brief.

**Brief:** {brief}

## Setup
1. Clone this repository
2. Open `index.html` in a web browser
3. Or visit the GitHub Pages URL

## Usage
This is a static web application. Simply open the `index.html` file in any modern web browser.

## Code Explanation
The project consists of:
- **index.html**: The main HTML structure
- **script.js**: Client-side JavaScript for dynamic functionality
- **style.css**: Styling for the application

## Evaluation Checks
This project was designed to pass the following checks:
{chr(10).join(f"- {check}" for check in checks)}

## License
MIT License

Copyright (c) {time.strftime("%Y")} {GITHUB_OWNER}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def generate_license() -> str:
    """Generate MIT LICENSE file."""
    return f"""MIT License

Copyright (c) {time.strftime("%Y")} {GITHUB_OWNER}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


@app.route("/api-endpoint", methods=["POST"])
def handle_request():
    """
    Main endpoint that handles both Round 1 (build) and Round 2 (revise) requests.
    """
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = [
            "email",
            "secret",
            "task",
            "round",
            "nonce",
            "brief",
            "checks",
            "evaluation_url",
        ]
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400

        # Verify secret
        if data["secret"] != SECRET:
            return jsonify({"error": "Invalid secret"}), 403

        email = data["email"]
        task = data["task"]
        round_num = data["round"]
        nonce = data["nonce"]
        brief = data["brief"]
        checks = data["checks"]
        evaluation_url = data["evaluation_url"]
        attachments = data.get("attachments", [])

        print(
            f"[INFO] Received request - Task: {task}, Round: {round_num}, Email: {email}"
        )

        # Return 200 immediately
        response_data = {
            "status": "accepted",
            "message": f"Processing task {task} round {round_num}",
            "task": task,
            "round": round_num,
        }

        # Process asynchronously (in a real production environment, use a task queue)
        # For now, we'll process synchronously but quickly

        if round_num == 1:
            # ROUND 1: Build and deploy new project
            result = handle_round_1(
                email,
                task,
                nonce,
                brief,
                checks,
                evaluation_url,
                attachments,
                round_num,
            )
        elif round_num == 2:
            # ROUND 2: Modify existing project
            result = handle_round_2(
                email,
                task,
                nonce,
                brief,
                checks,
                evaluation_url,
                attachments,
                round_num,
            )
        else:
            return jsonify({"error": f"Invalid round number: {round_num}"}), 400

        return jsonify(response_data), 200

    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return jsonify({"error": str(e)}), 500


def handle_round_1(
    email, task, nonce, brief, checks, evaluation_url, attachments, round_num
):
    """Handle Round 1: Build and deploy new project."""
    try:
        # Save attachments to temp directory
        with tempfile.TemporaryDirectory() as tmpdir:
            saved_files = _save_attachments(attachments, Path(tmpdir))
            print(f"[INFO] Saved {len(saved_files)} attachments")

        # Generate project using LLM
        print(f"[INFO] Generating project with LLM...")
        files = groq_generate_project(brief, attachments)

        # Add README.md
        files["README.md"] = generate_readme(task, brief, checks)

        # Add LICENSE
        files["LICENSE"] = generate_license()

        # Create unique repo name based on task
        repo_name = task.replace(" ", "-").lower()

        # Deploy to GitHub
        print(f"[INFO] Deploying to GitHub repo: {repo_name}")
        deploy_result = gh.deploy_project(
            repo_name, files, description=f"Project for {task}"
        )

        if "error" in deploy_result:
            print(f"[ERROR] Deployment failed: {deploy_result['error']}")
            return {"error": deploy_result["error"]}

        repo_url = deploy_result.get("repo_url")
        pages_url = deploy_result.get("live_url")

        # Get the latest commit SHA
        commit_sha = get_latest_commit_sha(repo_name)

        # Store repo info for round 2
        repos_database[task] = {
            "repo_name": repo_name,
            "repo_url": repo_url,
            "pages_url": pages_url,
            "commit_sha": commit_sha,
            "files": files,
        }

        # Wait a bit for GitHub Pages to deploy
        time.sleep(5)

        # Notify evaluation endpoint
        evaluation_payload = {
            "email": email,
            "task": task,
            "round": round_num,
            "nonce": nonce,
            "repo_url": repo_url,
            "commit_sha": commit_sha,
            "pages_url": pages_url,
        }

        notify_result = notify_evaluation(evaluation_url, evaluation_payload)
        print(f"[INFO] Round 1 complete. Notification: {notify_result}")

        return {"success": True, "repo_url": repo_url, "pages_url": pages_url}

    except Exception as e:
        print(f"[ERROR] Round 1 failed: {str(e)}")
        return {"error": str(e)}


def handle_round_2(
    email, task, nonce, brief, checks, evaluation_url, attachments, round_num
):
    """Handle Round 2: Modify existing project."""
    try:
        # Get existing repo info
        if task not in repos_database:
            return {"error": f"No repository found for task: {task}"}

        repo_info = repos_database[task]
        repo_name = repo_info["repo_name"]
        existing_files = repo_info["files"]

        # Save attachments
        with tempfile.TemporaryDirectory() as tmpdir:
            saved_files = _save_attachments(attachments, Path(tmpdir))
            print(f"[INFO] Saved {len(saved_files)} attachments for round 2")

        # Modify project using LLM
        print(f"[INFO] Modifying project with LLM...")
        modified_files = groq_modify_project(brief, attachments)

        # Update README.md
        modified_files["README.md"] = generate_readme(task, brief, checks)

        # Keep LICENSE unchanged
        if "LICENSE" not in modified_files:
            modified_files["LICENSE"] = generate_license()

        # Upload modified files to existing repo
        print(f"[INFO] Updating GitHub repo: {repo_name}")
        for filename, content in modified_files.items():
            gh.upload_file(
                repo_name, filename, content, message=f"Round 2 update: {brief}"
            )

        # Get the latest commit SHA
        commit_sha = get_latest_commit_sha(repo_name)

        # Update database
        repos_database[task]["commit_sha"] = commit_sha
        repos_database[task]["files"] = modified_files

        # Wait for GitHub Pages to redeploy
        time.sleep(5)

        # Notify evaluation endpoint
        evaluation_payload = {
            "email": email,
            "task": task,
            "round": round_num,
            "nonce": nonce,
            "repo_url": repo_info["repo_url"],
            "commit_sha": commit_sha,
            "pages_url": repo_info["pages_url"],
        }

        notify_result = notify_evaluation(evaluation_url, evaluation_payload)
        print(f"[INFO] Round 2 complete. Notification: {notify_result}")

        return {
            "success": True,
            "repo_url": repo_info["repo_url"],
            "pages_url": repo_info["pages_url"],
        }

    except Exception as e:
        print(f"[ERROR] Round 2 failed: {str(e)}")
        return {"error": str(e)}


def get_latest_commit_sha(repo_name: str) -> str:
    """Get the latest commit SHA for a repository."""
    try:
        url = f"https://api.github.com/repos/{GITHUB_OWNER}/{repo_name}/commits/main"
        headers = {
            "Authorization": f"token {GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json",
        }
        r = requests.get(url, headers=headers)
        r.raise_for_status()
        return r.json()["sha"]
    except Exception as e:
        print(f"[WARN] Could not get commit SHA: {e}")
        return "unknown"


@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify(
        {
            "status": "healthy",
            "timestamp": time.time(),
            "github_owner": GITHUB_OWNER,
            "repos_tracked": len(repos_database),
        }
    )


@app.route("/status", methods=["GET"])
def get_status():
    """Get service status and tracked repositories."""
    return jsonify(
        {
            "status": "active",
            "github_owner": GITHUB_OWNER,
            "tracked_tasks": list(repos_database.keys()),
            "total_repos": len(repos_database),
        }
    )


if __name__ == "__main__":
    print(f"[INFO] Starting LLM Code Deployment Server")
    print(f"[INFO] GitHub Owner: {GITHUB_OWNER}")
    print(f"[INFO] Endpoint: http://{HOST}:{PORT}/api-endpoint")
    app.run(host=HOST, port=PORT, debug=True)
