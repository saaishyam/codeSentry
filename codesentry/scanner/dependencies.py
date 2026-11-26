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