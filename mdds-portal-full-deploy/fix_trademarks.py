import glob
import os
import re

files = glob.glob('templates/*.html') + ['app.py', 'graph_helper.py', 'tag.py', 'translate_po.py']

for f in files:
    if not os.path.exists(f):
        continue
        
    with open(f, 'r', encoding='utf-8', errors='ignore') as file:
        content = file.read()
        
    new_content = content
    
    # Standardize to Zero Øut Method™
    # First, handle the malformed 'T' trademark issue
    new_content = new_content.replace('Zero Out MethodT', 'Zero Øut Method™')
    new_content = new_content.replace('Zero Øut MethodT', 'Zero Øut Method™')
    
    # Then handle 'Zero Out Method' without trademark or 'O' slash
    # We use regex to replace it ONLY if it is not immediately followed by ™
    new_content = re.sub(r'Zero Out Method(?!™)', r'Zero Øut Method™', new_content)
    new_content = re.sub(r'Zero Øut Method(?!™)', r'Zero Øut Method™', new_content)
    
    # Werner Institute copyright
    new_content = new_content.replace('Werner Vestibular Solutions', 'The Werner Institute')
    
    if new_content != content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Fixed {f}")
