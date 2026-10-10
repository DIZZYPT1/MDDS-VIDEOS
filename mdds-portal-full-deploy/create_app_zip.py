import zipfile
import os

zip_path = r'C:\Users\being\Downloads\app-proxy-fix.zip'

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.write('app.py', 'app.py')

print("Created app-proxy-fix.zip")
