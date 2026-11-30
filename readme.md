
# CodeSentry

**A Lightweight Python-Based Security Scanner for Software Projects**

CodeSentry is a command-line security analysis tool designed to identify common security issues in software projects. It scans project files, detects vulnerable dependencies, identifies exposed secrets, and checks for potentially insecure configurations.

## Features

- **Dependency Vulnerability Detection:** Identifies known vulnerabilities in Python dependencies using the OSV API.
- **CVSS Severity Classification:** Categorizes vulnerabilities as Critical, High, Medium, Low, or Unknown.
- **Secret Detection:** Detects potential hardcoded passwords, API keys, and tokens.
- **Configuration Analysis:** Identifies potentially unsafe configurations, including disabled SSL verification and exposed `.env` files.
- **JSON Reporting:** Generates structured JSON reports containing scan results.
- **Scan History:** Stores previous scan summaries using SQLite.
- **Command-Line Interface:** Provides simple commands for scanning projects, viewing reports, and checking scan history.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Requests | OSV API communication |
| OSV API | Dependency vulnerability information |
| CVSS | Vulnerability severity scoring |
| SQLite | Scan history storage |
| JSON | Report generation |
| Argparse | CLI argument handling |
| Unittest | Automated testing |

## Project Structure

```text
CodeSentry/
├── codesentry/
│   ├── core/
│   ├── reporting/
│   │   └── json_report.py
│   ├── scanner/
│   │   ├── configuration.py
│   │   ├── dependencies.py
│   │   ├── discovery.py
│   │   └── secrets.py
│   ├── storage/
│   │   └── database.py
│   └── main.py
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/saaishyam/CodeSentry.git
cd CodeSentry
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate it

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Scan a project

```bash
python -m codesentry.main scan /path/to/project
```

### View the latest report

```bash
python -m codesentry.main report --latest
```

### View scan history

```bash
python -m codesentry.main history
```

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

## Output

CodeSentry generates:

- `codesentry_report.json` — latest scan report.
- `codesentry.db` — SQLite database containing scan history.

Both files are generated automatically during scanning.

## Limitations

- Currently focuses on Python dependency files (`requirements.txt`).
- Secret detection uses pattern matching and may produce false positives or miss unfamiliar formats.
- Configuration checks currently cover a limited set of security issues.
- Vulnerability results depend on the availability and accuracy of the OSV database.
- Findings should be manually reviewed before making security decisions.

## Disclaimer

CodeSentry is an educational security analysis project. It is intended for defensive security testing and authorized software analysis. It does not guarantee that a project is completely secure.

## Author

**Saai Shyam**

GitHub: [@saaishyam](https://github.com/saaishyam)
