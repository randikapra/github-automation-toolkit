#!/usr/bin/env python3
import os
import sys
import argparse
import git
from github import Github
from utils import load_config, get_github_client, add_repo_to_config, get_gitignore_content

def create_github_repo(repo_name, description="", private=False):
    """Create repository on GitHub"""
    try:
        g = get_github_client()
        user = g.get_user()
        
        # Check if repo already exists
        try:
            repo = user.get_repo(repo_name)
            print(f"Repository {repo_name} already exists on GitHub")
            return repo
        except:
            pass
        
        # Create new repository
        repo = user.create_repo(
            name=repo_name,
            description=description,
            private=private,
            auto_init=False
        )
        print(f"Created GitHub repository: {repo.html_url}")
        return repo
        
    except Exception as e:
        print(f"Error creating GitHub repository: {e}")
        return None

def initialize_local_repo(project_path, repo_name):
    """Initialize local git repository and push to GitHub"""
    try:
        config = load_config()
        username = config["github"]["username"]
        token = config["github"]["token"]
        
        # Change to project directory
        os.chdir(project_path)
        
        # Initialize git if not already initialized
        try:
            repo = git.Repo(project_path)
            print("Git repository already initialized")
        except git.exc.InvalidGitRepositoryError:
            repo = git.Repo.init(project_path)
            print("Initialized git repository")
        
        # Create .gitignore if not exists
        gitignore_path = os.path.join(project_path, ".gitignore")
        if not os.path.exists(gitignore_path):
            with open(gitignore_path, "w") as f:
                f.write(get_gitignore_content())
            print("Created .gitignore file")
        
        # Add remote origin
        remote_url = f"https://{token}@github.com/{username}/{repo_name}.git"
        try:
            origin = repo.remote("origin")
            origin.set_url(remote_url)
        except:
            origin = repo.create_remote("origin", remote_url)
        
        # Add all files
        repo.git.add(".")
        
        # Commit
        try:
            repo.index.commit("Initial commit")
            print("Created initial commit")
        except:
            print("Nothing to commit or already committed")
        
        # Push to GitHub
        try:
            origin.push("main")
            print("Pushed to GitHub successfully")
        except:
            # Try pushing to master if main fails
            try:
                repo.git.checkout("-b", "main")
                origin.push("main")
                print("Pushed to GitHub successfully")
            except Exception as e:
                print(f"Error pushing to GitHub: {e}")
                return False
        
        return True
        
    except Exception as e:
        print(f"Error initializing local repository: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Create GitHub repo and upload project")
    parser.add_argument("--project-path", required=True, help="Path to local project")
    parser.add_argument("--repo-name", required=True, help="GitHub repository name")
    parser.add_argument("--description", default="", help="Repository description")
    parser.add_argument("--private", action="store_true", help="Create private repository")
    
    args = parser.parse_args()
    
    # Validate project path
    if not os.path.exists(args.project_path):
        print(f"Error: Project path {args.project_path} does not exist")
        return
    
    # Create GitHub repository
    repo = create_github_repo(args.repo_name, args.description, args.private)
    if not repo:
        print("Failed to create GitHub repository")
        return
    
    # Initialize and push local repository
    success = initialize_local_repo(args.project_path, args.repo_name)
    if success:
        # Add to configuration
        add_repo_to_config(args.repo_name, args.project_path, repo.html_url)
        print(f"\nSuccess! Repository created and uploaded:")
        print(f"GitHub URL: {repo.html_url}")
        print(f"Local Path: {args.project_path}")
        print(f"Added to configuration for auto-sync")
    else:
        print("Failed to upload project to GitHub")

if __name__ == "__main__":
    main()