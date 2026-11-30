import re

SECRET_PATTERNS = {
    "password": r'password\s*=\s*["\']([^"\']+)["\']',
    "api_key": r'api_key\s*=\s*["\']([^"\']+)["\']',
    "token": r'token\s*=\s*["\']([^"\']+)["\']'
}

def scan_secrets(files):
    findings = []

    for file in files:
        try:
            content = file.read_text(errors= "ignore")
        except OSError as e:
            print(f"Cannot read {file}: {e}")
            continue

        for secret_type, pattern in SECRET_PATTERNS.items():
            matches = re.finditer(pattern,content,re.IGNORECASE)

            for match in matches:
                findings.append({
                    "type" : secret_type,
                    "file" : str(file),
                    "line" : content[:match.start()].count("\n") + 1
                })

    return findings
