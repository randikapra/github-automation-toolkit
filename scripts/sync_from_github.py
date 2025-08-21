#!/usr/bin/env python3
import os
import sys
import argparse
import git
from utils import load_repos_config

def sync_repo_from_github(repo_name):
    """Sync local repository from GitHub"""
    try:
        repos_config = load_repos_config()
        
        if repo_name not in repos_config["repositories"]:
            print(f"Repository {repo_name} not found in configuration")
            return False
        
        repo_info = repos_config["repositories"][repo_name]
        local_path = repo_info["local_path"]
        
        if not os.path.exists(local_path):
            print(f"Local path {local_path} does not exist")
            return False
        
        # Change to repository directory
        os.chdir(local_path)
        
        # Get git repository
        try:
            repo = git.Repo(local_path)
        except git.exc.InvalidGitRepositoryError:
            print(f"No git repository found at {local_path}")
            return False
        
        # Stash local changes if any
        try:
            if repo.is_dirty():
                repo.git.stash()
                print("Stashed local changes")
                stashed = True
            else:
                stashed = False
        except:
            stashed = False
        
        # Fetch and pull from origin
        try:
            origin = repo.remote("origin")
            origin.fetch()
            
            # Get current branch
            current_branch = repo.active_branch.name
            
            # Pull changes
            origin.pull(current_branch)
            print(f"Synced {repo_name} from GitHub successfully")
            
            # Restore stashed changes if any
            if stashed:
                try:
                    repo.git.stash("pop")
                    print("Restored local changes")
                except:
                    print("Warning: Could not restore stashed changes")
            
            return True
            
        except Exception as e:
            print(f"Error syncing from GitHub: {e}")
            return False
            
    except Exception as e:
        print(f"Error syncing repository: {e}")
        return False

def sync_all_repos():
    """Sync all repositories from GitHub"""
    repos_config = load_repos_config()
    
    if not repos_config["repositories"]:
        print("No repositories configured for sync")
        return
    
    success_count = 0
    total_count = len(repos_config["repositories"])
    
    for repo_name, repo_info in repos_config["repositories"].items():
        if repo_info.get("auto_sync", True):
            print(f"\nSyncing {repo_name}...")
            if sync_repo_from_github(repo_name):
                success_count += 1
        else:
            print(f"Skipping {repo_name} (auto_sync disabled)")
    
    print(f"\nSync completed: {success_count}/{total_count} repositories synced successfully")

def main():
    parser = argparse.ArgumentParser(description="Sync repositories from GitHub")
    parser.add_argument("--repo-name", help="Specific repository to sync")
    parser.add_argument("--all", action="store_true", help="Sync all configured repositories")
    
    args = parser.parse_args()
    
    if args.repo_name:
        sync_repo_from_github(args.repo_name)
    elif args.all:
        sync_all_repos()
    else:
        print("Please specify --repo-name or --all")

if __name__ == "__main__":
    main()