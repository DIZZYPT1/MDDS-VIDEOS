import re

with open('app.py', 'r') as f:
    content = f.read()

# Add get_email_credentials if it doesn't exist
if 'def get_email_credentials():' not in content:
    helper_func = """
def get_email_credentials():
    creds = {
        "smtp_server": os.environ.get("SMTP_SERVER", "smtp.gmail.com"),
        "smtp_port": int(os.environ.get("SMTP_PORT", 465)),
        "smtp_username": os.environ.get("SMTP_USERNAME", "bwerner27811@gmail.com"),
        "smtp_password": os.environ.get("SMTP_PASSWORD", "")
    }
    
    if not creds["smtp_password"]:
        creds_path = os.path.join(os.path.dirname(__file__), 'email_credentials.json')
        if os.path.exists(creds_path):
            try:
                with open(creds_path, 'r') as f:
                    file_creds = json.load(f)
                    creds["smtp_server"] = file_creds.get("smtp_server", creds["smtp_server"])
                    creds["smtp_port"] = int(file_creds.get("smtp_port", creds["smtp_port"]))
                    creds["smtp_username"] = file_creds.get("smtp_username", creds["smtp_username"])
                    creds["smtp_password"] = file_creds.get("smtp_password", creds["smtp_password"])
            except Exception as e:
                print(f"Error reading email_credentials.json: {e}")
                
    return creds

"""
    # Insert right after the imports
    content = content.replace("app = Flask(__name__)", helper_func + "app = Flask(__name__)")


# Function 1: send_pdf_receipt
repl1 = """def send_pdf_receipt(to_email, pdf_bytes, form_name):
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        print("SMTP password not set. Skipping email.")
        return"""

content = re.sub(r'def send_pdf_receipt\(to_email, pdf_bytes, form_name\):.*?if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":\s*print\("SMTP password not set in email_credentials\.json\. Skipping email\."\)\s*return', repl1, content, flags=re.DOTALL)


# Function 2: send_assignment_email
repl2 = """def send_assignment_email(to_email, short_link, personal_note=""):
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        print("SMTP password not set. Skipping email.")
        return False"""

content = re.sub(r'def send_assignment_email\(to_email, short_link, personal_note=""\):.*?if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":\s*print\("SMTP password not set in email_credentials\.json\. Skipping email\."\)\s*return False', repl2, content, flags=re.DOTALL)


# Function 3: send_completion_notification
repl3 = """def send_completion_notification(client_id):
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        return False"""

content = re.sub(r'def send_completion_notification\(client_id\):.*?if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":\s*return False', repl3, content, flags=re.DOTALL)


# Function 4: send_client_documents_email
repl4 = """def send_client_documents_email(client_id, files):
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        return False"""

content = re.sub(r'def send_client_documents_email\(client_id, files\):.*?if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":\s*return False', repl4, content, flags=re.DOTALL)


with open('app.py', 'w') as f:
    f.write(content)

print("Done updating app.py")
