import zipfile
import os

zip_path = r'C:\Users\being\Downloads\persistence-fix.zip'

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.write('app.py', 'app.py')
    zf.write('graph_helper.py', 'graph_helper.py')

print("Created persistence-fix.zip")
