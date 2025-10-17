import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_KEY = os.getenv("GROQ_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"  # ✅ Correct endpoint


def groq_generate_project(brief: str, attachments=None) -> dict:
    if not GROQ_KEY:
        raise RuntimeError("GROQ_KEY not set")

    payload = {
        "model": "llama-3.1-8b-instant",  # Or your chosen Groq model
        "messages": [
            {
                "role": "user",
                "content": f"""
You are a code generator. Given the brief below, produce a minimal static website.
Return only a JSON object mapping relative file paths to the file contents as strings.
brief: {brief}
Return files: index.html, script.js, style.css
Do not include any analysis or extra text—respond with valid JSON only.
""",
            }
        ],
        "max_tokens": 3000,
    }

    headers = {
        "Authorization": f"Bearer {GROQ_KEY}",
        "Content-Type": "application/json",
    }

    r = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    out = r.json()

    # Extract assistant content
    text = out["choices"][0]["message"]["content"]
    files = json.loads(text)
    return files


def groq_modify_project(brief: str, attachments=None) -> dict:
    """
    Modify an existing project based on the brief.
    Similar to groq_generate_project but for modifications.
    """
    if not GROQ_KEY:
        raise RuntimeError("GROQ_KEY not set")

    prompt = f"""
You are a code modifier. Given the brief below, modify the existing project files.
Return only a JSON object mapping relative file paths to the updated file contents as strings.
brief: {brief}
Return files: index.html, script.js, style.css
Do not include any analysis or extra text—respond with valid JSON only.
"""

    headers = {
        "Authorization": f"Bearer {GROQ_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
    }

    r = requests.post(GROQ_API_URL, headers=headers, json=data, timeout=60)
    r.raise_for_status()
    out = r.json()

    text = out["choices"][0]["message"]["content"]
    files = json.loads(text)
    return files
