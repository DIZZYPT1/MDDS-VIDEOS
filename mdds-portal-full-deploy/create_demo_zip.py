import zipfile
import os

zip_path = r'C:\Users\being\Downloads\demographics-fix.zip'

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.write('templates/client_demographics.html', 'templates/client_demographics.html')

print("Created demographics-fix.zip")
