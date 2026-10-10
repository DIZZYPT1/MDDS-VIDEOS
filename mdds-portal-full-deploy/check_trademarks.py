import glob
import os

files = glob.glob('templates/*.html') + ['app.py', 'graph_helper.py']
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as file:
        content = file.read()
        
    missing = False
    
    # Check for instances without trademark
    if 'Zero Out Method ' in content or 'Zero Øut Method ' in content:
        missing = True
    if 'Zero Out Method"' in content or 'Zero Øut Method"' in content:
        missing = True
    if 'Zero Out Method<' in content or 'Zero Øut Method<' in content:
        missing = True
        
    if missing:
        print(f"Missing trademark in {f}")
        
    # Check for Werner Institute without copyright
    if 'Werner Institute' in content and '©' not in content:
        print(f"Missing copyright in {f}")
