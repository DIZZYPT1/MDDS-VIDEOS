import re

with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add the new route right before the client_dashboard route
new_route = """@app.route('/client/quick_log')
def client_quick_log():
    if not session.get('client_authenticated'):
        return redirect(url_for('client_login'))
        
    client_id = session.get('logged_in_client_id')
    
    # We need to get their demographics from the excel file to pass to the form,
    # or we can just pass empty strings since the form supports missing demographics.
    # Let's try to fetch the most recent demographics from the db.
    diagnosis, dob, age, gender = '', '', '', ''
    
    try:
        download_excel_from_onedrive(DATA_FILE)
        if os.path.exists(DATA_FILE):
            df = pd.read_excel(DATA_FILE).fillna('')
            if 'Client_ID' in df.columns:
                mask = df['Client_ID'].astype(str) == str(client_id)
                client_rows = df[mask]
                if not client_rows.empty:
                    last_row = client_rows.iloc[-1]
                    diagnosis = last_row.get('Diagnosis', '')
                    dob = last_row.get('DOB', '')
                    age = last_row.get('Age', '')
                    gender = last_row.get('Gender', '')
    except Exception as e:
        print(f"Error fetching demographics for quick log: {e}")
        
    # We pass 'dashboard_return' as remaining_forms so the form handler knows where to go next
    from urllib.parse import urlencode
    params = {
        'client_id': client_id,
        'diagnosis': diagnosis,
        'dob': dob,
        'age': age,
        'gender': gender,
        'remaining_forms': 'dashboard_return'
    }
    
    return redirect(f"/form/mdds_daily_log?{urlencode(params)}")

"""

content = content.replace("@app.route('/client/dashboard')", new_route + "@app.route('/client/dashboard')")

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added client_quick_log route.")
