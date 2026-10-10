from jinja2 import Environment, FileSystemLoader
env = Environment(loader=FileSystemLoader(r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\templates'))
import glob, os
for f in glob.glob(r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\templates\*.html'):
    try:
        env.get_template(os.path.basename(f))
    except Exception as e:
        print(f"{os.path.basename(f)}: {e}")
