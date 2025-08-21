#!/usr/bin/env python3
import os
import json

# Create config directory if it doesn't exist
os.makedirs("config", exist_ok=True)

# Create repos_config.json with the vision-data-toolkit entry
repos_config = {
    "repositories": {
        "vision-data-toolkit": {
            "local_path": "/home/oshadi/research_workspace/vision-data-toolkit",
            "github_url": "https://github.com/randikapra/vision-data-toolkit",
            "auto_sync": True
        }
    }
}

with open("config/repos_config.json", "w") as f:
    json.dump(repos_config, f, indent=2)

print("✅ Fixed config file - vision-data-toolkit added successfully!")
print("Repository URL: https://github.com/randikapra/vision-data-toolkit")
print("Local Path: /home/oshadi/research_workspace/vision-data-toolkit")