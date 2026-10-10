import os
import glob

template_dir = r"C:\Users\being\.gemini\antigravity\scratch\mdds-portal\templates"
html_files = glob.glob(os.path.join(template_dir, "*.html"))

for file_path in html_files:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    new_content = content
    # Common headers
    new_content = new_content.replace("Diagnosis Code:", "Condition / Focus:")
    
    # Patient -> Client instructions
    new_content = new_content.replace("Clinical Instructions to the Patient", "Instructions to the Client")
    new_content = new_content.replace("Patient Instructions", "Client Instructions")
    
    # Remove "clinical"
    new_content = new_content.replace("across each clinical domain", "across each domain")
    
    # Specific fix for intake.html
    new_content = new_content.replace("identifies if the patient has a hyper-plastic brain", "identifies if the client has a hyper-plastic brain")
    
    if new_content != content:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {os.path.basename(file_path)}")
