#!/usr/bin/env python3
"""
Script to create 136 random commits in 2024, 2025, and early 2026
"""
import os
import random
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
REPO_PATH = "/opt/testcommit"
NUM_COMMITS = 136

# Date ranges
# 2024: Jan 1, 2024 - Dec 31, 2024
# 2025: Jan 1, 2025 - Dec 31, 2025
# 2026: Jan 1, 2026 - Apr 28, 2026

start_date = datetime(2024, 1, 1)
end_date = datetime(2026, 4, 28)

# Calculate total days
total_days = (end_date - start_date).days

# Sample messages for commits
commit_messages = [
    "Update feature",
    "Fix bug",
    "Add new functionality",
    "Refactor code",
    "Improve performance",
    "Update documentation",
    "Add tests",
    "Fix typo",
    "Update config",
    "Add feature",
    "Remove unused code",
    "Improve UI",
    "Add validation",
    "Fix security issue",
    "Update dependencies",
    "Add logging",
    "Fix error handling",
    "Optimize query",
    "Add cache",
    "Update API",
    "Add comments",
    "Refactor module",
    "Fix memory leak",
    "Add error boundary",
]

def create_commits():
    # Initialize git repo if not exists
    if not os.path.exists(os.path.join(REPO_PATH, ".git")):
        os.chdir(REPO_PATH)
        os.system("git init")
        os.system("git config user.email 'test@example.com'")
        os.system("git config user.name 'Test User'")
    
    os.chdir(REPO_PATH)
    
    # Generate random dates
    random_dates = []
    for _ in range(NUM_COMMITS):
        random_day = random.randint(0, total_days)
        commit_date = start_date + timedelta(days=random_day)
        random_dates.append(commit_date)
    
    # Sort dates
    random_dates.sort()
    
    # Create commits
    for i, commit_date in enumerate(random_dates):
        # Create a random file with some content
        file_num = i % 10 + 1
        file_path = f"file_{file_num}.txt"
        
        with open(file_path, "a") as f:
            f.write(f"Commit {i+1} at {commit_date.strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Add file to git
        os.system(f"git add {file_path}")
        
        # Create commit with random date
        commit_msg = random.choice(commit_messages)
        date_str = commit_date.strftime('%Y-%m-%d %H:%M:%S')
        
        # Set GIT_AUTHOR_DATE and GIT_COMMITTER_DATE
        env = f"GIT_AUTHOR_DATE='{date_str}' GIT_COMMITTER_DATE='{date_str}'"
        os.system(f"{env} git commit -m '{commit_msg} #{i+1}'")
        
        print(f"Created commit {i+1}/{NUM_COMMITS} on {date_str}")
    
    print(f"\nTotal commits created: {NUM_COMMITS}")
    print("Run 'git log' to see the commit history")

if __name__ == "__main__":
    create_commits()