from pathlib import Path
import shutil
import json
import csv
import time
from datetime import datetime

# Personal details
student_id = "tupm-25-0799"
student_name = "Renz Bimmao"

# Base directory
documents_path = Path.home() / "OneDrive" / "Documents" / "Activity_5_Bimmao"
documents_path.mkdir(parents=True, exist_ok=True)

# === Activity 1: Create and Write to a File ===
file_path = documents_path / f"intro_{student_id}.txt"
file_path.write_text(f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!")
print(f"File created and text written at: {file_path}")

# === Activity 2: Read File Content ===
content = file_path.read_text()
print("File content:\n", content)

# === Activity 3: Append to a File ===
with file_path.open("a") as f:
    f.write("\nThis is a new line.")
print(f"Line appended to: {file_path}")

# === Activity 4: Write Multiple Lines ===
lines_file = documents_path / f"lines_{student_id}.txt"
lines = ["Line 1", "Line 2", "Line 3"]
with lines_file.open("w") as f:
    f.write("\n".join(lines))
print(f"Multiple lines written to: {lines_file}")

# === Activity 5: Read File Line by Line ===
with lines_file.open("r") as f:
    for line in f:
        print(line.strip())

# === Activity 6: Count Words in File ===
text = lines_file.read_text()
word_count = len(text.split())
print(f"{student_name} (ID: {student_id}) - Word count in file '{lines_file.name}': {word_count}")

# === Activity 7: Copy File ===
dst = documents_path / f"intro_copy_{student_id}.txt"
shutil.copy(file_path, dst)
print(f"File copied successfully from {file_path.name} to {dst.name}.")

# === Activity 8: Rename File ===
new_file = documents_path / f"intro_renamed_{student_id}.txt"
dst.rename(new_file)
print(f"File renamed successfully from {dst.name} to {new_file.name}.")

# === Activity 9: Delete File ===
if new_file.exists():
    new_file.unlink()
    print(f"File deleted successfully from: {new_file}")
else:
    print(f"No file found to delete at: {new_file}")

# === Activity 10: Create Directory ===
new_dir = documents_path / f"data_{student_id}"
new_dir.mkdir(parents=True, exist_ok=True)
print(f"Subdirectory created at: {new_dir}")

# === Activity 11: Write JSON File ===
data = {"name": student_name, "age": 21, "course": "Python Programming"}
json_file = new_dir / f"student_{student_id}.json"
with json_file.open("w") as f:
    json.dump(data, f, indent=4)
print(f"JSON file written at: {json_file}")

# === Activity 12: Read JSON File ===
with json_file.open("r") as f:
    data = json.load(f)
print(data)

# === Activity 13: Write CSV File ===
csv_file = documents_path / f"students_{student_id}.csv"
rows = [
    ["Name", "Student ID", "Score"],
    ["Anna", "2025-1001", 90],
    ["Ben", "2025-1002", 85],
    [student_name, student_id, 95]
]
with csv_file.open("w", newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)
print(f"CSV file created at: {csv_file}")

# === Activity 14: Read CSV File ===
with csv_file.open("r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# === Activity 15: File Not Found Handling ===
missing_file = documents_path / f"missing_file_{student_id}.txt"
try:
    print(missing_file.read_text())
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")

# === Activity 16: Count .txt Files ===
txt_files = list(documents_path.glob("*.txt"))
print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path}")
for file in txt_files:
    print(file.name)

# === Activity 17: File Metadata ===
if file_path.exists():
    stat = file_path.stat()
    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    print(f"File {file_path.name} not found for Student ID: {student_id}")

# === Activity 18: Uppercase and Number Lines ===
if not lines_file.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    lines_file.write_text("\n".join(sample_lines))
lines = lines_file.read_text().splitlines()
with lines_file.open("w") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")
print(f"Lines formatted and updated in file: {lines_file}")

# === Activity 19: Reverse File Content ===
if not lines_file.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    lines_file.write_text("\n".join(sample_lines))
lines = lines_file.read_text().splitlines()
lines.reverse()
with lines_file.open("w") as f:
    f.write("\n".join(lines))
print(f"File lines reversed for Student ID: {student_id}")

# === Activity 20: Merge Two Files ===
merged = documents_path / f"merged_{student_id}.txt"
if not file_path.exists():
    file_path.write_text(f"Welcome {student_id} to File Handling in Python!")
if not lines_file.exists():
    lines_file.write_text("Line 1\nLine 2\nLine 3")
with merged.open("w") as mf:
    mf.write(file_path.read_text())
    mf.write("\n")
    mf.write(lines_file.read_text())
print(f"Files merged successfully for Student ID: {student_id}")

# === Additional Exercise 1: Robust Error Handling ===
try:
    with open("nonexistent.txt", "r", encoding="utf-8") as f:
        data = f.read()
except FileNotFoundError:
    print("Error: File does not exist.")

# === Additional Exercise 2: Timestamped Backup Automatically ===
original_path = documents_path / f"intro_{student_id}.txt"
if original_path.exists():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{original_path.stem}_backup_{timestamp}{original_path.suffix}"
    backup_path = original_path.parent / backup_name
    shutil.copy(original_path, backup_path)
    print(f"Backup created: {backup_path}")
else:
    print("No original file found to back up.")

# === Additional Exercise 3: Handling User Input Errors ===
filename = input("Enter filename: ").strip()
if not filename.endswith(".txt"):
    print("Warning: Filename should end with '.txt'. Appending extension.")
    filename += ".txt"
file_path = documents_path / filename
file_path.write_text("This is a test file with validated input.")
print(f"File created: {file_path}")

# === Additional Exercise 4: Detecting File Type and Size ===
file_path = documents_path / "data.txt"
if not file_path.exists():
    file_path.write_text("Sample data for testing.")
if file_path.suffix == ".txt" and file_path.stat().st_size < 100000:
    with open(file_path, "r", encoding="utf-8") as f:
        print(f.read())
else:
    print("File is either too large or not a .txt file.")
