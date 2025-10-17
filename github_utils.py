import requests
import base64
import json
import time


class GithubHelper:
    """A helper class for interacting with the GitHub API — including repo creation, file uploads, and GitHub Pages publishing."""

    def __init__(self, token: str, owner: str):
        self.token = token
        self.owner = owner
        self.api_base = "https://api.github.com"

    def _headers(self):
        """Return headers for authenticated GitHub API requests."""
        return {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json",
        }

    # ---------------------------
    # Core GitHub API Methods
    # ---------------------------

    def create_repo(self, repo_name: str, description: str = "", private: bool = False):
        """Create a new GitHub repository."""
        url = f"{self.api_base}/user/repos"
        payload = {
            "name": repo_name,
            "description": description,
            "private": private,
            "auto_init": True,
        }
        r = requests.post(url, headers=self._headers(), json=payload)
        r.raise_for_status()
        print(f"[INFO] Created repository: {repo_name}")
        return r.json()

    def upload_file(
        self, repo: str, path: str, content: str, message: str = "Add file"
    ):
        """Upload or update a file in the repository."""
        url = f"{self.api_base}/repos/{self.owner}/{repo}/contents/{path}"

        # Get SHA if file exists
        sha = None
        r = requests.get(url, headers=self._headers())
        if r.status_code == 200:
            sha = r.json().get("sha")

        payload = {
            "message": message,
            "content": base64.b64encode(content.encode()).decode(),
        }
        if sha:
            payload["sha"] = sha

        r = requests.put(url, headers=self._headers(), json=payload)
        r.raise_for_status()
        print(f"[INFO] Uploaded {path} to {repo}")
        return r.json()

    def enable_pages(self, repo: str, branch: str = "main"):
        """Enable GitHub Pages for the repo (serves from root)."""
        url = f"{self.api_base}/repos/{self.owner}/{repo}/pages"
        payload = {"source": {"branch": branch, "path": "/"}}

        r = requests.post(url, headers=self._headers(), json=payload)
        if r.status_code not in (201, 204):
            print(f"[WARN] GitHub Pages might need manual setup: {r.text}")
            return {"error": f"GitHub Pages enable failed: {r.text}"}

        print(f"[INFO] GitHub Pages enabled for {repo}")
        return {"message": "GitHub Pages enabled successfully"}

    def list_repos(self):
        """List all repositories for the authenticated user."""
        url = f"{self.api_base}/user/repos"
        r = requests.get(url, headers=self._headers())
        r.raise_for_status()
        return r.json()

    # ---------------------------
    # High-Level Automation
    # ---------------------------

    def deploy_project(self, repo_name: str, files: dict, description: str = ""):
        """
        Create a new GitHub repo, upload project files, and enable GitHub Pages.
        Returns the live site URL if successful.
        """
        try:
            # Step 1: Create repo
            repo_data = self.create_repo(
                repo_name, description=description, private=False
            )
            time.sleep(2)  # allow repo to initialize

            # Step 2: Upload all project files
            for filename, content in files.items():
                self.upload_file(repo_name, filename, content)

            # Step 3: Enable GitHub Pages
            pages = self.enable_pages(repo_name)

            # Step 4: Construct live URL
            live_url = f"https://{self.owner}.github.io/{repo_name}/"
            print(f"[SUCCESS] Project deployed: {live_url}")

            return {
                "repo_url": repo_data.get("html_url"),
                "pages": pages,
                "live_url": live_url,
            }

        except Exception as e:
            return {"error": str(e)}
