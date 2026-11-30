import json
from pathlib import Path

def save_report(data, output_file):
    output_path = Path(output_file)

    with output_path.open("w") as file:
        json.dump(data,file, indent=4)

def load_report(report_file):
    with open(report_file, "r") as file:
        return json.load(file)