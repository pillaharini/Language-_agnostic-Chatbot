
import os
import json
from pathlib import Path

def analyze_directory(root_path):
    stats = {
        "files_count": 0,
        "dirs_count": 0,
        "total_size": 0,
        "extensions": {},
        "loc_by_lang": {
            "Python": {"files": 0, "lines": 0},
            "JavaScript": {"files": 0, "lines": 0},
            "HTML": {"files": 0, "lines": 0},
            "CSS": {"files": 0, "lines": 0},
            "SQL": {"files": 0, "lines": 0},
            "Other": {"files": 0, "lines": 0}
        },
        "model_files": [],
        "structure": []
    }

    ignore_dirs = {'.git', '__pycache__', 'node_modules', 'venv', 'env', '.idea', '.vscode'}
    
    for root, dirs, files in os.walk(root_path):
        # Filter ignored dirs
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        
        rel_path = os.path.relpath(root, root_path)
        if rel_path == ".":
            rel_path = ""
            
        stats["dirs_count"] += len(dirs)
        stats["structure"].append(f"Directory: {rel_path} (Contains: {len(files)} files, {len(dirs)} subdirs)")

        for file in files:
            stats["files_count"] += 1
            file_path = os.path.join(root, file)
            size = os.path.getsize(file_path)
            stats["total_size"] += size
            
            ext = os.path.splitext(file)[1].lower()
            stats["extensions"][ext] = stats["extensions"].get(ext, 0) + 1
            
            # Model detection
            if ext in ['.joblib', '.pkl', '.h5', '.pt', '.pth', '.onnx']:
                stats["model_files"].append(os.path.join(rel_path, file))

            # LOC Counting
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = sum(1 for _ in f)
                    
                if ext == '.py':
                    stats["loc_by_lang"]["Python"]["files"] += 1
                    stats["loc_by_lang"]["Python"]["lines"] += lines
                elif ext in ['.js', '.jsx', '.ts', '.tsx']:
                    stats["loc_by_lang"]["JavaScript"]["files"] += 1
                    stats["loc_by_lang"]["JavaScript"]["lines"] += lines
                elif ext == '.html':
                    stats["loc_by_lang"]["HTML"]["files"] += 1
                    stats["loc_by_lang"]["HTML"]["lines"] += lines
                elif ext == '.css':
                    stats["loc_by_lang"]["CSS"]["files"] += 1
                    stats["loc_by_lang"]["CSS"]["lines"] += lines
                elif ext == '.sql':
                    stats["loc_by_lang"]["SQL"]["files"] += 1
                    stats["loc_by_lang"]["SQL"]["lines"] += lines
                else:
                    stats["loc_by_lang"]["Other"]["files"] += 1
                    stats["loc_by_lang"]["Other"]["lines"] += lines
            except Exception as e:
                print(f"Error reading {file_path}: {e}")

    return stats

if __name__ == "__main__":
    # Assuming script is run from project root or we pass it
    # We will hardcode the path known from the user session for safety in this environment
    project_path = r"z:/vijaya/cse a/02 c - A" 
    results = analyze_directory(project_path)
    print(json.dumps(results, indent=2))
