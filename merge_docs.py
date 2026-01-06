
import os
import glob

def merge_sections():
    output_file = "C:\\Users\\Sweet.Vellyn_Vgvvlsa\\.gemini\\antigravity\\brain\\2e938b77-e27a-40c0-95f2-17dbe09c0607\\PROJECT_DOCUMENTATION.md"
    
    # Order is important
    files_to_merge = [
        "SECTION_01_ABSTRACT.md",
        "SECTION_02_INTRODUCTION.md",
        "SECTION_03_OBJECTIVES_SCOPE.md",
        "SECTION_04_LITERATURE_REVIEW.md",
        "SECTION_05_EXISTING_SYSTEMS.md",
        "SECTION_06_PROPOSED_METHODOLOGY.md",
        "SECTION_07_SYSTEM_ARCHITECTURE.md",
        "SECTION_08_TECHNOLOGY_STACK.md"
    ]
    
    base_path = "C:\\Users\\Sweet.Vellyn_Vgvvlsa\\.gemini\\antigravity\\brain\\2e938b77-e27a-40c0-95f2-17dbe09c0607"
    
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.write("# LANGUAGE AGNOSTIC CAMPUS CHATBOT - COMPREHENSIVE DOCUMENTATION\n\n")
        
        for filename in files_to_merge:
            full_path = os.path.join(base_path, filename)
            if os.path.exists(full_path):
                print(f"Merging {filename}...")
                with open(full_path, 'r', encoding='utf-8') as infile:
                    outfile.write(infile.read())
                    outfile.write("\n\n") # Ensure separation
                
                # Delete after merge
                os.remove(full_path)
            else:
                print(f"Warning: {filename} not found.")

if __name__ == "__main__":
    merge_sections()
