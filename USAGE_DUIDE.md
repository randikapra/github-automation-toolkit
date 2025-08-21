# GitHub Automation Toolkit - Complete Guide

## 🚀 Initial Setup (One-time only)

### Step 1: Create GitHub Token
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Set expiration (recommend 90 days)
4. Select these scopes only:
   - ☑️ **repo** (Full control of private repositories)  
   - ☑️ **workflow** (Update GitHub Action workflows)
5. Click "Generate token"
6. **COPY THE TOKEN IMMEDIATELY** (you won't see it again)

### Step 2: Setup Automation Toolkit
```bash
# Create toolkit directory
mkdir ~/github-automation-toolkit
cd ~/github-automation-toolkit

# Create all required files (copy from artifacts provided)
# Create directory structure:
mkdir -p config scripts .github/workflows

# Install dependencies
pip install -r requirements.txt

# Run setup
python setup.py
# Enter your GitHub token when prompted
# Username: randikapra (default)
```

### Step 3: Create Required Scripts
Copy these files from the artifacts:
- `requirements.txt`
- `setup.py`
- `config/config.json` (template)
- `config/repos_config.json`
- `scripts/utils.py`
- `scripts/create_and_upload.py`
- `scripts/sync_from_github.py`
- `scripts/quick_commit.py`
- `.github/workflows/auto_sync.yml`

---

## 📤 Upload New Project to GitHub

### Method 1: Using Automation Script
```bash
cd ~/github-automation-toolkit

# Upload any project
python scripts/create_and_upload.py \
  --project-path "/path/to/your/project" \
  --repo-name "your-repo-name" \
  --description "Your project description"

# For private repo, add --private flag
python scripts/create_and_upload.py \
  --project-path "/path/to/your/project" \
  --repo-name "your-repo-name" \
  --private
```

### Example (vision-data-toolkit):
```bash
cd ~/github-automation-toolkit

python scripts/create_and_upload.py \
  --project-path "/home/oshadi/research_workspace/vision-data-toolkit" \
  --repo-name "vision-data-toolkit"
```

---

## 💾 Commit Changes to GitHub

### Method 1: Manual Git Commands
```bash
# Go to your project directory
cd /path/to/your/project

# Check what changed
git status

# Add all changes
git add .

# Commit with message
git commit -m "Describe your changes here"

# Push to GitHub
git push origin main
```

### Method 2: Using Quick Commit Script
```bash
cd ~/github-automation-toolkit

# Quick commit with default message
python scripts/quick_commit.py --repo-name "vision-data-toolkit"

# Quick commit with custom message
python scripts/quick_commit.py --repo-name "vision-data-toolkit" -m "Fixed data processing bug"
```

### Method 3: One-liner (from project directory)
```bash
git add . && git commit -m "Your changes" && git push origin main
```

---

## 📥 Sync Changes FROM GitHub to Local

### When someone else makes changes on GitHub:
```bash
cd ~/github-automation-toolkit

# Sync specific repository
python scripts/sync_from_github.py --repo-name "vision-data-toolkit"

# Sync ALL configured repositories
python scripts/sync_from_github.py --all
```

### Manual sync (alternative):
```bash
cd /path/to/your/project
git pull origin main
```

---

## 🔄 Auto-Sync Setup (Optional)

The GitHub Actions workflow automatically syncs every 30 minutes:

1. Upload the automation toolkit itself to GitHub:
```bash
cd ~/github-automation-toolkit

# Initialize as git repo
git init
git add .
git commit -m "Initial automation toolkit"

# Create GitHub repo and push
python scripts/create_and_upload.py \
  --project-path "/home/oshadi/github-automation-toolkit" \
  --repo-name "github-automation-toolkit"
```

2. The workflow in `.github/workflows/auto_sync.yml` will run automatically

---

## 📋 Daily Workflow

### 1. Making Changes to Your Code
```bash
# 1. Edit your code files
# 2. Test your changes
# 3. Commit to GitHub:

cd ~/github-automation-toolkit
python scripts/quick_commit.py --repo-name "vision-data-toolkit" -m "Added new feature"
```

### 2. Getting Changes from GitHub
```bash
cd ~/github-automation-toolkit
python scripts/sync_from_github.py --repo-name "vision-data-toolkit"
```

### 3. Check Repository Status
```bash
cd /home/oshadi/research_workspace/vision-data-toolkit
git status
git log --oneline -5  # See last 5 commits
```

---

## 🛠 Common Commands Reference

### Project Management
```bash
# Upload new project
python scripts/create_and_upload.py --project-path "/path/to/project" --repo-name "project-name"

# Quick commit changes
python scripts/quick_commit.py --repo-name "project-name" -m "Your message"

# Sync from GitHub
python scripts/sync_from_github.py --repo-name "project-name"
```

### Git Basics (Manual)
```bash
git status          # Check status
git add .           # Add all changes
git commit -m "msg" # Commit changes
git push origin main # Push to GitHub
git pull origin main # Pull from GitHub
git log --oneline   # View commit history
```

### Check Configuration
```bash
cd ~/github-automation-toolkit
cat config/repos_config.json  # View configured repos
```

---

## 🚨 Troubleshooting

### Missing Config File Error
```bash
cd ~/github-automation-toolkit
python quick_fix.py  # Use the fix script provided earlier
```

### Authentication Issues
```bash
# Recreate token and update config
python setup.py
```

### Repository Not Found
```bash
# Check if repo exists in config
cat config/repos_config.json
```

### Merge Conflicts
```bash
cd /path/to/your/project
git status
# Resolve conflicts manually, then:
git add .
git commit -m "Resolved conflicts"
git push origin main
```

---

## 📁 Directory Structure
```
~/github-automation-toolkit/
├── config/
│   ├── config.json           # GitHub credentials
│   └── repos_config.json     # Repository configurations
├── scripts/
│   ├── create_and_upload.py  # Upload new projects
│   ├── sync_from_github.py   # Sync from GitHub
│   ├── quick_commit.py       # Quick commit tool
│   └── utils.py              # Helper functions
├── .github/workflows/
│   └── auto_sync.yml         # Auto-sync workflow
├── requirements.txt          # Dependencies
├── setup.py                  # Initial setup
└── README.md                 # Documentation
```

---

## ✅ Quick Checklist

**Initial Setup:**
- [ ] Created GitHub token
- [ ] Ran `python setup.py`
- [ ] Created all required scripts
- [ ] Uploaded first project successfully

**Daily Usage:**
- [ ] Make code changes
- [ ] Run quick commit: `python scripts/quick_commit.py --repo-name "project-name" -m "message"`
- [ ] Sync when needed: `python scripts/sync_from_github.py --repo-name "project-name"`

**Current Status:**
- ✅ vision-data-toolkit uploaded to: https://github.com/randikapra/vision-data-toolkit
- ✅ Local path: `/home/oshadi/research_workspace/vision-data-toolkit`
- ✅ Auto-sync configured

---

## 🎯 Examples for vision-data-toolkit

```bash
# Commit changes to vision-data-toolkit
cd ~/github-automation-toolkit
python scripts/quick_commit.py --repo-name "vision-data-toolkit" -m "Updated image processing pipeline"

# Sync vision-data-toolkit from GitHub
python scripts/sync_from_github.py --repo-name "vision-data-toolkit"

# Check vision-data-toolkit status
cd /home/oshadi/research_workspace/vision-data-toolkit
git status
```

**GitHub Repository:** https://github.com/randikapra/vision-data-toolkit