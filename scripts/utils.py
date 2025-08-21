import json
import os
from github import Github
from dotenv import load_dotenv

load_dotenv()

def load_config():
    """Load configuration from config.json"""
    with open("config/config.json", "r") as f:
        return json.load(f)

def load_repos_config():
    """Load repositories configuration"""
    with open("config/repos_config.json", "r") as f:
        return json.load(f)

def save_repos_config(config):
    """Save repositories configuration"""
    with open("config/repos_config.json", "w") as f:
        json.dump(config, f, indent=2)

def get_github_client():
    """Get authenticated GitHub client"""
    config = load_config()
    token = config["github"]["token"]
    return Github(token)

def add_repo_to_config(repo_name, local_path, github_url):
    """Add repository to configuration"""
    repos_config = load_repos_config()
    repos_config["repositories"][repo_name] = {
        "local_path": local_path,
        "github_url": github_url,
        "auto_sync": True
    }
    save_repos_config(repos_config)

def get_gitignore_content():
    """Standard .gitignore content"""
    return """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Project specific
.env
config/config.json
*.log
"""