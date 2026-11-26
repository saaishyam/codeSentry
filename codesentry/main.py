import argparse
from pathlib import Path
from codesentry.scanner.discovery import find_files
from codesentry.scanner.dependencies import find_dependency_files

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

def main():
    parser = argparse.ArgumentParser(prog="codesentry", description="Light weight security scanner for software projects.")
    parser.add_argument("command", choices=["scan","history","report"])
    parser.add_argument("target",nargs="?", default=".")
    parser.add_argument("--latest", action="store_true")

   #print(f"{GREEN}Scan complete{RESET}")
    args = parser.parse_args()

    if args.command == "scan":

        target = Path(args.target)

        if not target.exists():
                print("Error: target does not exists")
                return
        elif not target.is_dir():
                print("Error: target must be a directory")
                return
            

        files = find_files(target)
        packages = find_dependency_files(files)

        print(f"Path:{target}")
        print(f"Found {len(files)} files")
        
        for name,version in packages:
             print(f"{name}:{version}")

    elif args.command == "history":
        pass
        #shows SCAN ID , DATE AND TIME , SCANNED PATH, NUMBER OF FILES, AND NUMBER OF FINDINDGS
    elif args.command == "report":
    #SHOWS REPORT IN THE FORM OF JSON

        if args.latest:
             print("Showing latest Report")
        else:
             print("Use --latest to view the latest report.")

    else:
         print("Error:Not a valid command")
    

if __name__ == "__main__":
    main()