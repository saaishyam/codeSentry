from pathlib import Path

def find_files(target):
    target = Path(target)
    files = []
    SKIP_DIRS = (".git",".venv","__pycache__")

    for item in target.rglob("*"):
            if(
                item.is_file()
                and item.name != "codesentry_report.json"
                and not any(part in SKIP_DIRS for part in item.parts)
            ):
                files.append(item)

    return files