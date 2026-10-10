import zipfile
import os

zip_path = r'C:\Users\being\Downloads\integration-update.zip'

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.write('app.py', 'app.py')
    zf.write('templates/client_dashboard.html', 'templates/client_dashboard.html')
    zf.write('templates/ctsib.html', 'templates/ctsib.html')

print("Created integration-update.zip")
