import zipfile
import os

zip_path = r'C:\Users\being\Downloads\vr-dashboard-update.zip'

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.write('templates/client_dashboard.html', 'templates/client_dashboard.html')

print("Created vr-dashboard-update.zip")
