import os                          # Work with file and folder paths
import shutil                      # Copy files and preserve metadata
import sys                         # Handle command-line arguments
from datetime import datetime      # Add timestamp to backup folder

# Check if the user provided enough arguments
if len(sys.argv) < 3:
    print("Usage: python backup.py <source_folder> <backup_folder>")
    sys.exit(1)  # Exit if arguments are missing

source = sys.argv[1]              # First argument = source folder
backup_root = sys.argv[2]         # Second argument = root backup folder

# Verify source folder exists
if not os.path.isdir(source):
    print(f"Error: Source folder '{source}' does not exist.")
    sys.exit(1)

# Create a timestamped backup folder
timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")   # Format: 20250912-213045
backup_folder = os.path.join(backup_root, f"backup-{timestamp}")
os.makedirs(backup_folder, exist_ok=True)

file_count = 0   # Counter for files copied

# Walk through the source folder recursively
for root, dirs, files in os.walk(source):
    for file in files:
        src_file = os.path.join(root, file)   # Full path of the source file

        # Preserve folder structure in backup
        relative_path = os.path.relpath(root, source)
        dest_dir = os.path.join(backup_folder, relative_path)
        os.makedirs(dest_dir, exist_ok=True)

        # Destination path
        dest_file = os.path.join(dest_dir, file)
        shutil.copy2(src_file, dest_file)   # Copy file with metadata (timestamps)
        file_count += 1

print(f"✅ Backup completed! {file_count} files copied to {backup_folder}")
