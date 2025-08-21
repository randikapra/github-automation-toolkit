# GitHub Automation Toolkit

Reusable automation scripts for creating GitHub repositories and syncing changes between local and remote repositories.

## Quick Start

1. **Setup:**
   ```bash
   pip install -r requirements.txt
   python setup.py
   ```

2. **Upload your first project:**
   ```bash
   python scripts/create_and_upload.py --project-path "/path/to/vision-data-toolkit" --repo-name "vision-data-toolkit"
   ```

3. **Sync from GitHub:**
   ```bash
   python scripts/sync_from_github.py --repo-name "vision-data-toolkit"
   ```

## Features

- ✅ Create GitHub repositories without manual setup
- ✅ Upload local projects automatically
- ✅ Bi-directional sync (local ↔ GitHub)
- ✅ Auto-sync via GitHub Actions
- ✅ Reusable for multiple projects
- ✅ Configuration management

## Commands

### Create and Upload Project
```bash
python scripts/create_and_upload.py --project-path "/path/to/project" --repo-name "my-repo" [--private] [--description "My project"]
```

### Sync from GitHub
```bash
# Sync specific repo
python scripts/sync_from_github.py --repo-name "my-repo"

# Sync all configured repos
python scripts/sync_from_github.py --all
```

## GitHub Token

Create a Personal Access Token at: https://github.com/settings/tokens
Required scopes: `repo`, `workflow`