"""
Simple deployment helper script
Starts the Flask server and provides deployment instructions
"""

import os
import sys
import subprocess
from dotenv import load_dotenv

load_dotenv()

def check_environment():
    """Check if all required environment variables are set."""
    required_vars = ['GITHUB_TOKEN', 'GITHUB_OWNER', 'SECRET', 'GROQ_KEY']
    missing = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        print("❌ Missing environment variables:")
        for var in missing:
            print(f"   - {var}")
        print("\n💡 Please add these to your .env file")
        return False
    
    print("✅ All environment variables are set!")
    return True


def print_deployment_options():
    """Print deployment options."""
    print("\n" + "="*60)
    print("  🚀 FLASK API DEPLOYMENT OPTIONS")
    print("="*60)
    
    print("\n📌 OPTION 1: ngrok (Fastest - Recommended for Testing)")
    print("-" * 60)
    print("1. Download ngrok from: https://ngrok.com/download")
    print("2. Extract and run: ngrok http 8000")
    print("3. Copy the HTTPS URL (e.g., https://abc123.ngrok-free.app)")
    print("4. Your endpoint: https://your-url.ngrok-free.app/api-endpoint")
    
    print("\n📌 OPTION 2: Render.com (Free Cloud Hosting)")
    print("-" * 60)
    print("1. Push code to GitHub")
    print("2. Go to: https://render.com")
    print("3. Create Web Service from GitHub repo")
    print("4. Add environment variables in dashboard")
    print("5. Deploy!")
    
    print("\n📌 OPTION 3: Railway.app (Easy & Free)")
    print("-" * 60)
    print("1. Push code to GitHub")
    print("2. Go to: https://railway.app")
    print("3. Deploy from GitHub repo")
    print("4. Add environment variables")
    print("5. Auto-deploy!")
    
    print("\n📌 OPTION 4: Heroku (Classic)")
    print("-" * 60)
    print("1. Install Heroku CLI")
    print("2. heroku create your-app")
    print("3. Set config vars")
    print("4. git push heroku main")
    
    print("\n" + "="*60)
    print("📖 Full instructions in: DEPLOYMENT_STEPS.md")
    print("="*60)


def start_server():
    """Start the Flask server."""
    print("\n🚀 Starting Flask API Server...")
    print("📡 Server will be available at: http://0.0.0.0:8000")
    print("📋 API Endpoint: http://0.0.0.0:8000/api-endpoint")
    print("\n💡 To make this public, use ngrok or deploy to cloud")
    print("   See DEPLOYMENT_STEPS.md for instructions")
    print("\n⏹️  Press Ctrl+C to stop the server\n")
    
    try:
        # Run the Flask app
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped!")


def main():
    """Main function."""
    print("\n" + "="*60)
    print("  🎯 LLM CODE DEPLOYMENT - DEPLOYMENT HELPER")
    print("="*60)
    
    # Check environment
    if not check_environment():
        print("\n❌ Please fix environment variables before deploying")
        return
    
    # Print deployment options
    print_deployment_options()
    
    # Ask user what to do
    print("\nWhat would you like to do?")
    print("1. Start Flask server locally (for ngrok)")
    print("2. Just show deployment instructions")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        start_server()
    elif choice == "2":
        print("\n📖 Check DEPLOYMENT_STEPS.md for detailed instructions")
        print("\n💡 Quick Start with ngrok:")
        print("   1. Download ngrok from https://ngrok.com/download")
        print("   2. Run: python app.py (in one terminal)")
        print("   3. Run: ngrok http 8000 (in another terminal)")
        print("   4. Copy the HTTPS URL from ngrok")
        print("   5. Use that URL in your Google Form submission")
    else:
        print("\n👋 Goodbye!")


if __name__ == "__main__":
    main()
