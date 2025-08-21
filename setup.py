import os
import json
from getpass import getpass

def setup():
    print("GitHub Automation Toolkit Setup")
    print("=" * 40)
    
    # Get GitHub token
    token = getpass("Enter your GitHub Personal Access Token: ")
    username = input("Enter your GitHub username [randikapra]: ").strip() or "randikapra"
    
    # Create config directory
    os.makedirs("config", exist_ok=True)
    
    # Create main config
    config = {
        "github": {
            "username": username,
            "token": token
        },
        "local": {
            "workspace_base": os.path.expanduser("~/workspace")
        }
    }
    
    with open("config/config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    # Create repos config
    repos_config = {
        "repositories": {}
    }
    
    with open("config/repos_config.json", "w") as f:
        json.dump(repos_config, f, indent=2)
    
    # Create .env file
    with open(".env", "w") as f:
        f.write(f"GITHUB_TOKEN={token}\n")
        f.write(f"GITHUB_USERNAME={username}\n")
    
    print("\nSetup completed!")
    print("Config files created in config/ directory")
    print("Make sure to add .env and config/ to your .gitignore")

if __name__ == "__main__":
    setup()