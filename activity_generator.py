import argparse
import os
import random
import subprocess
from datetime import datetime, timedelta

def run_command(command):
    try:
        subprocess.run(command, check=True, shell=True)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {command}")
        print(e)
        exit(1)

def main():
    parser = argparse.ArgumentParser(description="Generate fake GitHub activity.")
    parser.add_argument("--repository", help="URL of the remote repository to push to.")
    parser.add_argument("--max_commits", type=int, default=10, help="Maximum number of commits per day.")
    parser.add_argument("--frequency", type=int, default=80, help="Percentage of days to commit (0-100).")
    parser.add_argument("--days_before", type=int, default=365, help="Number of days to go back.")
    parser.add_argument("--days_after", type=int, default=0, help="Number of days to continue after today.")
    parser.add_argument("--no_weekends", action="store_true", help="Do not commit on weekends.")
    
    args = parser.parse_args()

    if not os.path.exists(".git"):
        run_command("git init")

    start_date = datetime.now() - timedelta(days=args.days_before)
    end_date = datetime.now() + timedelta(days=args.days_after)
    
    delta = end_date - start_date
    
    print(f"Generating activity from {start_date.date()} to {end_date.date()}...")

    for i in range(delta.days + 1):
        current_date = start_date + timedelta(days=i)
        
        if args.no_weekends and current_date.weekday() >= 5:
            continue
            
        if random.randint(0, 100) < args.frequency:
            num_commits = random.randint(1, args.max_commits)
            for _ in range(num_commits):
                commit_date = current_date + timedelta(minutes=random.randint(0, 1440))
                date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
                
                # Create/update a file to commit
                with open("activity.txt", "a") as f:
                    f.write(f"Commit on {date_str}\n")
                
                run_command("git add activity.txt")
                
                # Set GIT_AUTHOR_DATE and GIT_COMMITTER_DATE
                env = os.environ.copy()
                env["GIT_AUTHOR_DATE"] = date_str
                env["GIT_COMMITTER_DATE"] = date_str
                
                # We need to pass env to subprocess, but run_command uses shell=True and doesn't easily accept env with the current wrapper.
                # Let's modify the command to set env vars inline for shell execution (Windows/Linux compatible-ish, but let's stick to python subprocess env parameter for better cross-platform support if we weren't using shell=True, but since we are using shell=True on Windows, setting env vars inline is tricky).
                # Actually, subprocess.run accepts 'env' argument. Let's update run_command or call subprocess directly here.
                
                subprocess.run(f'git commit -m "Commit on {date_str}"', shell=True, check=True, env=env)

    print("Activity generation complete.")

    # Disable auto gc to avoid Windows file locking issues
    run_command("git config gc.auto 0")

    if args.repository:
        try:
            # Check if remote origin already exists
            subprocess.run("git remote get-url origin", shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("Remote 'origin' already exists.")
        except subprocess.CalledProcessError:
            run_command(f"git remote add origin {args.repository}")
            
        print(f"Pushing to {args.repository}...")
        run_command("git branch -M main")
        run_command("git push -u origin main")
        print(f"Successfully pushed to {args.repository}")

if __name__ == "__main__":
    main()
