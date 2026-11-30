CONFIG_RULES = {
    ".env": "Environment file found",
    "debug": "Debug mode may be enabled",
    "verify=False": "SSL verification disabled"
}

def scan_configuration(files):
    findings = []

    for file in files:
        if "codesentry/scanner" in str(file):
            continue
        try:
             content = file.read_text(errors= "ignore")
        except OSError as e:
            print(f"Cannot read {file}: {e}")
            continue

        for rule, description in CONFIG_RULES.items():
            if rule== ".env" and file.name == ".env":
                findings.append({
                    "rule" : rule,
                    "description": description,
                    "file": str(file)
                })

            elif rule != ".env" and rule in content:
                findings.append({
                    "rule" : rule,
                    "description": description,
                    "file": str(file)
                })

    return findings