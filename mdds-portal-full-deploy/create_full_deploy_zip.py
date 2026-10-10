import zipfile
import os

zip_path = r'C:\Users\being\Downloads\mdds-portal-full-deploy.zip'

exclude_dirs = {'venv', '__pycache__', '.git'}
exclude_files = {'.env', 'assignments.db', 'Zero_Out_Method_Data.xlsx', 'patient_data.xlsx', 'cloudflared.exe', 'token_cache.bin', 'tunnel.log'}
exclude_ext = {'.pyc'}

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk('.'):
        # Remove excluded dirs in-place to prevent os.walk from entering them
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        
        for file in files:
            if file in exclude_files or any(file.endswith(ext) for ext in exclude_ext):
                continue
                
            # Skip python scripts used for maintenance/creation
            if file.startswith('create_') and file.endswith('.zip.py'):
                continue
            if file.endswith('.py') and file != 'app.py' and file != 'graph_helper.py':
                # Well, let's just include all Python files just in case, except known scripts
                pass
                
            file_path = os.path.join(root, file)
            # Remove leading .\
            arcname = file_path.replace('.\\', '')
            if arcname.startswith('./'):
                arcname = arcname[2:]
                
            zf.write(file_path, arcname)

print(f"Created {zip_path}")
