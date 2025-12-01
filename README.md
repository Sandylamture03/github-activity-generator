# GitHub Activity Generator

A powerful Python script created by **Sandylamture03** that helps you generate a rich GitHub Contribution Graph for your account.

## About
I built this tool to demonstrate how GitHub's contribution graph works and to provide a simple way to backfill activity for educational purposes.

## Disclaimer
This script is for educational purposes.

## Prerequisites
- Python 3.x
- Git

## How to use

1.  **Create a new, empty repository** on GitHub. Do not initialize it with a README, .gitignore, or License.
2.  **Clone this repository** or download the `activity_generator.py` script.
3.  **Run the script** inside a directory where you want to generate the git history.

### Basic Usage

To generate activity for the last year and push to your new repository:

```bash
python activity_generator.py --repository=YOUR_REPO_URL
```

Replace `YOUR_REPO_URL` with the SSH or HTTPS URL of your new repository (e.g., `git@github.com:username/repo.git` or `https://github.com/username/repo.git`).

### Customization

You can customize the activity generation with the following arguments:

- `--max_commits`: Maximum number of commits per day (default: 10).
- `--frequency`: Percentage of days to commit (0-100) (default: 80).
- `--days_before`: Number of days to go back (default: 365).
- `--days_after`: Number of days to continue after today (default: 0).
- `--no_weekends`: Do not commit on weekends.
- `--repository`: URL of the remote repository to push to. If not provided, commits are created locally but not pushed.

### Examples

Generate lighter activity (max 5 commits/day, 50% of days):
```bash
python activity_generator.py --max_commits=5 --frequency=50
```

Generate activity without weekends:
```bash
python activity_generator.py --no_weekends
```

Generate activity for the last 30 days only:
```bash
python activity_generator.py --days_before=30
```

## Troubleshooting

- **Activity not showing up?** It might take a few minutes for GitHub to reindex your activity.
- **Private repository?** Ensure you have enabled "Show private contributions" in your GitHub profile settings if you are pushing to a private repo.
- **Wrong email?** Ensure your local git config `user.email` matches your GitHub account email.
