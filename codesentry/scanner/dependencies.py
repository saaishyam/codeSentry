import requests
from cvss import CVSS3

def find_dependency_files(files):
    deps = []

    for item in files:
        if item.name == "requirements.txt":
            deps.append(item)

    packages = []

    for file in deps:
        content = file.read_text()

        for line in content.splitlines():

            line = line.strip()

            if not line or line.startswith("#"):
                continue
            
            parts = line.split("==")
            
            if len(parts) == 2:
                packages.append(parts)

    return packages

def check_vulnerabilities(packages):
    seen = set()
    vulnerabilities = []

    for name, version in packages:
        payload = {
            "package":{
                "name" : name,
                "ecosystem" : "PyPI"
            },
            "version" : version
        }

        url = "https://api.osv.dev/v1/query"

        try:
            response = requests.post(url,json=payload,timeout=10)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as e:
            print(f"OSV API error: {e}")
            continue

        if response.status_code == 200:
            data = response.json()
            for vuln in data.get("vulns", []):
                vuln["package"] = name
                vuln["version"] = version

                ids = [vuln["id"]] + vuln.get("aliases",[])

                if any(id in seen for id in ids):
                    continue

                seen.update(ids)
                vulnerabilities.append(vuln)

    return vulnerabilities