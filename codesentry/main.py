
import argparse
from pathlib import Path

from cvss import CVSS3, CVSS4

from codesentry.scanner.discovery import find_files
from codesentry.scanner.dependencies import (
    find_dependency_files,
    check_vulnerabilities
)
from codesentry.scanner.secrets import scan_secrets
from codesentry.scanner.configuration import scan_configuration
from codesentry.reporting.json_report import save_report, load_report
from codesentry.storage.database import init_db, save_scan, get_history


RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"


def get_severity(vuln):
    severity = vuln.get("severity", [])
    score = None

    if severity:
        try:
            if severity[0]["type"].startswith("CVSS_V3"):
                score = CVSS3(severity[0]["score"]).scores()[0]
            elif severity[0]["type"] == "CVSS_V4":
                score = CVSS4(severity[0]["score"]).scores()[0]
        except (ValueError, KeyError, TypeError):
            pass

    if score is None:
        return "Unknown", None

    if score >= 9:
        return "Critical", score
    elif score >= 7:
        return "High", score
    elif score >= 4:
        return "Medium", score
    elif score > 0:
        return "Low", score

    return "Unknown", score


def main():
    parser = argparse.ArgumentParser(
        prog="codesentry",
        description="Lightweight security scanner for software projects."
    )

    parser.add_argument("command", choices=["scan", "history", "report"])
    parser.add_argument("target", nargs="?", default=".")
    parser.add_argument("--latest", action="store_true")

    args = parser.parse_args()

    if args.command == "scan":

        target = Path(args.target)

        if not target.exists():
            print(f"{RED}Error: Target does not exist.{RESET}")
            return

        if not target.is_dir():
            print(f"{RED}Error: Target must be a directory.{RESET}")
            return

        print(f"\n{BOLD}{CYAN}CodeSentry Security Scanner{RESET}")
        print(f"{CYAN}{'=' * 40}{RESET}")
        print(f"Scanning: {target}\n")

        files = find_files(target)
        packages = find_dependency_files(files)
        vulnerabilities = check_vulnerabilities(packages)
        secrets = scan_secrets(files)
        config_findings = scan_configuration(files)

        severity_counts = {
            "Critical": 0,
            "High": 0,
            "Medium": 0,
            "Low": 0,
            "Unknown": 0
        }

        print(f"{BOLD}SECRET FINDINGS{RESET}")
        print("-" * 40)

        for secret in secrets:
            print(
                f"{RED}[!] {secret['type']} found in "
                f"{secret['file']} at line {secret['line']}{RESET}"
            )

        if not secrets:
            print(f"{GREEN}No secrets detected.{RESET}")

        print(f"\nTotal secrets: {len(secrets)}")

        print(f"\n{BOLD}CONFIGURATION FINDINGS{RESET}")
        print("-" * 40)

        for finding in config_findings:
            print(
                f"{YELLOW}[!] {finding['description']} "
                f"- {finding['file']}{RESET}"
            )

        if not config_findings:
            print(f"{GREEN}No configuration issues detected.{RESET}")

        print(f"\nTotal configuration issues: {len(config_findings)}")

        print(f"\n{BOLD}DEPENDENCY VULNERABILITIES{RESET}")
        print("-" * 40)

        for vuln in vulnerabilities:
            severity_label, score = get_severity(vuln)
            severity_counts[severity_label] += 1

            color = {
                "Critical": RED,
                "High": RED,
                "Medium": YELLOW,
                "Low": CYAN,
                "Unknown": RESET
            }.get(severity_label, RESET)

            summary = (
                vuln.get("summary")
                or vuln.get("details")
                or "No description available"
            )

            print(f"\n{BOLD}{vuln['id']}{RESET}")
            print(f"Package: {vuln['package']} {vuln['version']}")
            print(f"Severity: {color}{severity_label}{RESET}")

            if score is not None:
                print(f"CVSS Score: {score}")

            print(f"Description: {summary}")

        if not vulnerabilities:
            print(f"{GREEN}No known dependency vulnerabilities detected.{RESET}")

        print(f"\n{BOLD}SEVERITY SUMMARY{RESET}")
        print("-" * 40)

        for level, count in severity_counts.items():
            print(f"{level}: {count}")

        init_db()

        save_scan(
            str(target),
            len(files),
            len(vulnerabilities),
            len(secrets),
            len(config_findings)
        )

        report_data = {
            "path": str(target),
            "files_scanned": len(files),
            "vulnerabilities": vulnerabilities,
            "secrets": secrets,
            "configuration_issues": config_findings
        }

        save_report(report_data, "codesentry_report.json")

        print(f"\n{GREEN}JSON report saved successfully.{RESET}")

        print(f"\n{BOLD}SCAN SUMMARY{RESET}")
        print("-" * 40)
        print(f"Target: {target}")
        print(f"Files scanned: {len(files)}")
        print(f"Vulnerabilities: {len(vulnerabilities)}")
        print(f"Secrets: {len(secrets)}")
        print(f"Configuration issues: {len(config_findings)}")
        print(f"\n{GREEN}Scan completed.{RESET}")

    elif args.command == "history":

        init_db()
        records = get_history()

        if not records:
            print("No scan history available.")
            return

        print(f"\n{BOLD}{CYAN}SCAN HISTORY{RESET}")
        print("=" * 40)

        for record in records:
            print(f"\nScan ID: {record[0]}")
            print(f"Path: {record[1]}")
            print(f"Files: {record[2]}")
            print(f"Vulnerabilities: {record[3]}")
            print(f"Secrets: {record[4]}")
            print(f"Configuration issues: {record[5]}")
            print(f"Date: {record[6]}")
            print("-" * 40)

    elif args.command == "report":

        if args.latest:
            try:
                report = load_report("codesentry_report.json")
            except (FileNotFoundError, ValueError):
                print(f"{RED}Error: No valid report found.{RESET}")
                return

            print(f"\n{BOLD}{CYAN}LATEST SCAN REPORT{RESET}")
            print("=" * 40)
            print(f"Scan path: {report['path']}")
            print(f"Files scanned: {report['files_scanned']}")
            print(f"Vulnerabilities: {len(report['vulnerabilities'])}")
            print(f"Secrets: {len(report['secrets'])}")
            print(
                f"Configuration issues: "
                f"{len(report['configuration_issues'])}"
            )

            for finding in report["configuration_issues"]:
                print(
                    f"- {finding['description']} "
                    f"({finding['file']})"
                )

        else:
            print("Use --latest to view the latest report.")


if __name__ == "__main__":
    main()
