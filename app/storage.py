from pathlib import Path
import json

DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "issues.json"


def load_issues():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        content = f.read()
        if content.strip():
            return json.loads(content)


def save_issues(issues):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(issues, f, indent=2)
