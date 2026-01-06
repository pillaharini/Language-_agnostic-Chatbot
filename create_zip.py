
import os
import zipfile
import subprocess

def create_zip():
    # Define exclusion patterns (folders and files)
    EXCLUDE_DIRS = {
        'venv', '__pycache__', '.git', '.idea', '.vscode', 'node_modules',
        'pytest_cache', 'models'  # Exclude heavy models if any, re-download on setup
    }
    EXCLUDE_EXTENSIONS = {'.pyc', '.pyo', '.pyd', '.Log', '.tmp'}
    
    # Specific files to exclude
    EXCLUDE_FILES = {'chatbot.db-journal', 'project_export.zip'}

    # Use a parent directory or a specific name for the zip
    zip_filename = "Language_Agnostic_Chatbot_Export.zip"
    
    # Get the current directory (project root)
    root_dir = os.getcwd()
    
    print(f"Zipping project from: {root_dir}")
    print(f"Creating archive: {zip_filename}")
    
    count = 0
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(root_dir):
            # Modify dirs in-place to skip excluded directories
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            
            for file in files:
                if file in EXCLUDE_FILES:
                    continue
                
                _, ext = os.path.splitext(file)
                if ext in EXCLUDE_EXTENSIONS:
                    continue
                
                # Full path
                file_path = os.path.join(root, file)
                # Relative path for the zip
                arcname = os.path.relpath(file_path, root_dir)
                
                print(f"Adding: {arcname}")
                zipf.write(file_path, arcname)
                count += 1
                
    print(f"\nSuccess! Added {count} files to {zip_filename}")

if __name__ == "__main__":
    create_zip()
