import os

# Define base path
base_path = r"C:\Users\Sweet.Vellyn_Vgvvlsa\.gemini\antigravity\brain\2e938b77-e27a-40c0-95f2-17dbe09c0607"

# Define file list
files_to_merge = [
    "PROJECT_DOCUMENTATION.md",
    "temp_appendix_ultimate_analysis.md",
    "temp_appendix_ultimate_analysis_part2.md",
    "temp_appendix_ultimate_analysis_part3.md"
]

output_file = "ULTIMATE_PROJECT_DOCUMENTATION.md"
output_path = os.path.join(base_path, output_file)

def merge_files():
    print(f"Starting merge into {output_file}...")
    
    with open(output_path, "w", encoding="utf-8") as outfile:
        # Write Title Header if creating new file, or rely on active doc's header
        # outfile.write("# ULTIMATE LANGUAGE AGNOSTIC CAMPUS CHATBOT DOCUMENTATION\n\n")
        
        for filename in files_to_merge:
            file_path = os.path.join(base_path, filename)
            if os.path.exists(file_path):
                print(f"Merging {filename}...")
                try:
                    with open(file_path, "r", encoding="utf-8") as infile:
                        content = infile.read()
                        outfile.write("\n\n")  # Spacing
                        outfile.write(content)
                        outfile.write("\n\n")  # Spacing
                except Exception as e:
                    print(f"Error reading {filename}: {e}")
            else:
                print(f"Warning: {filename} not found at {file_path}")

    print(f"Successfully created {output_file} at {output_path}")

if __name__ == "__main__":
    merge_files()
