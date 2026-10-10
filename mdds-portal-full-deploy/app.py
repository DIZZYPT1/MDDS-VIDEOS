import os
import openpyxl
import datetime
import smtplib
from email.message import EmailMessage
import base64
import json
from flask import Flask, render_template, request, redirect, url_for, send_file, session, jsonify
from flask_babel import Babel, _
import pandas as pd
from datetime import datetime
import secrets
import sqlite3
import re
import uuid
from functools import wraps
from werkzeug.utils import secure_filename
from graph_helper import get_auth_url, process_auth_callback, get_graph_token, download_excel_from_onedrive, upload_excel_to_onedrive, upload_client_document_to_onedrive
from item_intelligence import analyze_item_level_telemetry
from exercise_library import CLINICAL_EXERCISES_MASTER, CLINICAL_EXERCISE_CATEGORIES, CLINICAL_PRESET_PROTOCOLS

def get_production_base_url(client_provided_url=None):
    DEFAULT_LIVE_URL = "https://zom-portal-1.onrender.com"
    
    # 1. Check explicit environment overrides
    if os.environ.get('APP_BASE_URL'):
        return os.environ.get('APP_BASE_URL').rstrip('/')
    if os.environ.get('RENDER_EXTERNAL_URL'):
        return os.environ.get('RENDER_EXTERNAL_URL').rstrip('/')
        
    # 2. Check current request domain (filter out localhost and dead tunnels)
    try:
        if request and request.host_url:
            host = request.host_url.rstrip('/')
            if 'localhost' not in host and '127.0.0.1' not in host and 'trycloudflare.com' not in host:
                return host
    except:
        pass
        
    # 3. Check client provided URL from frontend (filter out localhost and dead tunnels)
    if client_provided_url:
        u = str(client_provided_url).rstrip('/')
        if 'localhost' not in u and '127.0.0.1' not in u and 'trycloudflare.com' not in u:
            return u
            
    return DEFAULT_LIVE_URL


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

from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)
app.secret_key = 'zero_out_method_secret_key'

def get_locale():
    lang = request.args.get('lang')
    if lang in ['en', 'es', 'fr', 'it', 'pt']:
        session['lang'] = lang
    return session.get('lang', 'en')

babel = Babel(app, locale_selector=get_locale)

PORTAL_VERSION = "v3.9.2"
PORTAL_BUILD_DATE = "2026-10-10"
PORTAL_RELEASE_TAG = "v3.9.2-Production-Release"

@app.context_processor
def inject_version_metadata():
    return {
        'portal_version': PORTAL_VERSION,
        'portal_build_date': PORTAL_BUILD_DATE,
        'portal_release_tag': PORTAL_RELEASE_TAG
    }

@app.route('/api/version', methods=['GET'])
def api_version():
    resp = jsonify({
        "success": True,
        "version": PORTAL_VERSION,
        "build_date": PORTAL_BUILD_DATE,
        "release_tag": PORTAL_RELEASE_TAG,
        "environment": "production" if os.environ.get('RENDER') else "development",
        "brand": "The Zero Øut Method™",
        "author": "Brian Werner, PT, MPT",
        "copyright": "Copyright © 2026 Brian Werner, PT, MPT. All Rights Reserved. Patent Pending."
    })
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp, 200

BASE_DIR = '/var/data' if os.path.exists('/var/data') else ('/data' if os.path.exists('/data') else os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, 'Zero_Out_Method_Data.xlsx')
DB_FILE = os.path.join(BASE_DIR, 'assignments.db')

def init_db():
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=['Client_ID', 'Diagnosis', 'Date', 'DOB', 'Age', 'Gender', 'Questionnaire', 'Total_Score', 'Responses'])
        df.to_excel(DATA_FILE, index=False)

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_assignments_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS assignments
                 (token TEXT PRIMARY KEY, client_id TEXT, client_email TEXT, diagnosis TEXT, dob TEXT, age TEXT, gender TEXT, forms TEXT, date_created TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS protocols
                 (client_id TEXT PRIMARY KEY, settings_json TEXT, last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS uploaded_documents
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, client_id TEXT, filename TEXT, original_filename TEXT, file_type TEXT, file_size TEXT, upload_date TEXT, status TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS client_generator_telemetry
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  client_id TEXT NOT NULL,
                  client_name TEXT,
                  diagnosis TEXT,
                  generator_version TEXT,
                  device_os TEXT,
                  event_type TEXT,
                  parameters_json TEXT,
                  telemetry_json TEXT,
                  timestamp TEXT,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS prescribed_exercises
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  client_id TEXT NOT NULL,
                  prescription_title TEXT,
                  diagnosis TEXT,
                  exercises_json TEXT,
                  notes TEXT,
                  prescribed_by TEXT,
                  prescribed_date TEXT,
                  status TEXT DEFAULT 'ACTIVE',
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

init_db()
init_assignments_db()

ADMIN_USER = 'BWERNER1022'
ADMIN_PASS = '2026!MwBw2026!'

@app.route('/provider/login', methods=['GET', 'POST'])
def provider_login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if username == ADMIN_USER and password == ADMIN_PASS:
            session['provider_authenticated'] = True
            return redirect(url_for('dashboard'))
        else:
            return render_template('provider_login.html', error="Invalid username or password.")
            
    return render_template('provider_login.html')

@app.route('/provider/logout')
def provider_logout():
    session.pop('provider_authenticated', None)
    return redirect(url_for('provider_login'))

@app.route('/auth/login')
def auth_login():
    redirect_uri = url_for('authorized', _external=True)
    return redirect(get_auth_url(session, redirect_uri))

@app.route('/callback')
def authorized():
    success, error = process_auth_callback(session, request.args)
    if not success:
        return f"Login failure: {error}"
    return redirect(url_for('dashboard'))

def get_stock_portfolio(df):
    if df.empty:
        return [], {
            'total_clients': 0,
            'green_count': 0, 'yellow_count': 0, 'red_count': 0,
            'green_pct': 0, 'yellow_pct': 0, 'red_pct': 0,
            'flare_count': 0,
            'ticker_items': []
        }
        
    portfolio = []
    import ast
    
    client_ids = [c for c in df['Client_ID'].dropna().unique() if str(c).strip()]
    
    for cid in client_ids:
        cdf = df[df['Client_ID'] == cid].copy()
        try:
            cdf['Parsed_Date'] = pd.to_datetime(cdf['Date'], errors='coerce')
            cdf = cdf.sort_values(by='Parsed_Date')
        except:
            pass
            
        client_name = ''
        if 'Client_Name' in cdf.columns:
            names = [str(n).strip() for n in cdf['Client_Name'] if str(n).strip() and str(n).lower() != 'nan']
            if names:
                client_name = names[-1]
        if not client_name:
            client_name = f"Client {cid}"
            
        diagnosis = 'MdDS'
        if 'Diagnosis' in cdf.columns:
            diags = [str(d).strip() for d in cdf['Diagnosis'] if str(d).strip() and str(d).lower() != 'nan']
            if diags:
                diagnosis = diags[-1]
                
        scores_history = []
        last_session_type = "Check-in"
        last_log_date = str(cdf['Date'].iloc[-1]) if not cdf.empty else "Recent"
        last_notes = ""
        
        stim_rows = cdf[cdf['Questionnaire'].astype(str).str.contains('Stimulus|Daily Log|Severity|Check-In|Quick', case=False, na=False)]
        target_rows = stim_rows if not stim_rows.empty else cdf[cdf['Total_Score'].notna()]
        
        for _, row in target_rows.iterrows():
            q_name = str(row.get('Questionnaire', ''))
            score_val = None
            session_type = "Post-OPK" if "OPK" in q_name else ("Daily" if "Daily" in q_name else "Assessment")
            note_val = ""
            color_val = ""
            
            try:
                resp = ast.literal_eval(str(row.get('Responses', '{}')))
                if isinstance(resp, dict):
                    if 'score' in resp:
                        score_val = float(resp['score'])
                    if 'color' in resp:
                        color_val = str(resp['color']).lower()
                    if 'session_type' in resp:
                        session_type = resp['session_type']
                    if 'notes' in resp:
                        note_val = resp['notes']
            except:
                pass
                
            if score_val is None:
                try:
                    raw_sc = float(row.get('Total_Score', 0))
                    score_val = min(10.0, max(0.0, raw_sc / 10.0)) if raw_sc > 10 else raw_sc
                except:
                    score_val = 0.0
                    
            if not color_val:
                color_val = 'green' if score_val <= 3 else ('yellow' if score_val <= 6 else 'red')
                
            scores_history.append({
                'score': round(score_val, 1),
                'color': color_val,
                'session_type': session_type,
                'notes': note_val,
                'date': str(row.get('Date', '')).split(' ')[0]
            })
            last_session_type = session_type
            last_log_date = str(row.get('Date', ''))
            last_notes = note_val

        if scores_history:
            latest_score = scores_history[-1]['score']
            latest_color = scores_history[-1]['color']
            prev_score = scores_history[-2]['score'] if len(scores_history) > 1 else latest_score
            delta = round(latest_score - prev_score, 1)
        else:
            latest_score, latest_color, delta = 0.0, 'green', 0.0
            
        recent_scores = [item['score'] for item in scores_history[-8:]] or [latest_score]
        if len(recent_scores) == 1:
            points_str = "0,18.0 120,18.0"
        else:
            step = 120 / (len(recent_scores) - 1)
            points_str = " ".join([f"{i*step:.1f},{36 - (sc/10.0)*32 - 2:.1f}" for i, sc in enumerate(recent_scores)])
            
        portfolio.append({
            'client_id': str(cid),
            'client_name': client_name,
            'diagnosis': diagnosis,
            'latest_score': latest_score,
            'latest_color': latest_color,
            'delta': delta,
            'delta_abs': abs(delta),
            'improving': delta < 0,
            'worsening': delta > 0,
            'sparkline_points': points_str,
            'recent_scores': recent_scores,
            'last_session_type': last_session_type,
            'last_log_date': last_log_date,
            'last_notes': last_notes,
            'total_sessions': len(scores_history) if scores_history else len(cdf)
        })
        
    portfolio.sort(key=lambda x: (0 if x['latest_color'] == 'red' else (1 if x['latest_color'] == 'yellow' else 2), -x['latest_score']))
    
    total_clients = len(portfolio)
    green_count = sum(1 for p in portfolio if p['latest_color'] == 'green')
    yellow_count = sum(1 for p in portfolio if p['latest_color'] == 'yellow')
    red_count = sum(1 for p in portfolio if p['latest_color'] == 'red')
    
    green_pct = round((green_count / total_clients * 100) if total_clients else 0)
    yellow_pct = round((yellow_count / total_clients * 100) if total_clients else 0)
    red_pct = round((red_count / total_clients * 100) if total_clients else 0)
    
    summary = {
        'total_clients': total_clients,
        'green_count': green_count,
        'yellow_count': yellow_count,
        'red_count': red_count,
        'green_pct': green_pct,
        'yellow_pct': yellow_pct,
        'red_pct': red_pct,
        'flare_count': red_count,
        'ticker_items': portfolio
    }
    return portfolio, summary

@app.route('/')
def dashboard():
    if not session.get('provider_authenticated'):
        return redirect(url_for('provider_login'))
        
    if not get_graph_token():
        return render_template('index.html', records=[], error="Please click 'Connect to OneDrive' to authenticate.")
        
    try:
        download_excel_from_onedrive(DATA_FILE)
    except Exception as e:
        print("Warning: Could not fetch from OneDrive.", e)

    if os.path.exists(DATA_FILE):
        df = pd.read_excel(DATA_FILE)
        # Handle migration from Patient_ID to Client_ID
        if 'Patient_ID' in df.columns and 'Client_ID' not in df.columns:
            df.rename(columns={'Patient_ID': 'Client_ID'}, inplace=True)
            df.to_excel(DATA_FILE, index=False)
            
        for col in ['Client_Name', 'Age', 'DOB', 'Gender', 'Diagnosis']:
            if col not in df.columns:
                df[col] = ''
            
        records = df.to_dict('records')
        portfolio_data, market_summary = get_stock_portfolio(df)
    else:
        records = []
        portfolio_data, market_summary = [], {'total_clients': 0, 'green_count': 0, 'yellow_count': 0, 'red_count': 0, 'green_pct': 0, 'yellow_pct': 0, 'red_pct': 0, 'flare_count': 0, 'ticker_items': []}
    return render_template('index.html', records=records, portfolio_data=portfolio_data, market_summary=market_summary)

def get_global_cohort_analytics(df):
    if df.empty:
        return {
            'summary': {
                'total_clients': 0, 'total_submissions': 0, 'total_cohorts': 0,
                'retested_clients': 0, 'retest_rate': 0, 'recovery_rate': 0,
                'improving_clients': 0, 'stable_clients': 0, 'flaring_clients': 0,
                'dhi_baseline_mean': None, 'dhi_latest_mean': None, 'dhi_delta': None, 'dhi_pct_change': None,
                'mdds_baseline_mean': None, 'mdds_latest_mean': None, 'mdds_delta': None, 'mdds_pct_change': None,
                'balance_baseline_mean': None, 'balance_latest_mean': None, 'balance_delta': None, 'balance_pct_change': None,
                'abc_baseline_mean': None, 'abc_latest_mean': None, 'abc_delta': None,
            },
            'cohort_list': ['All Cohorts'],
            'cohort_data': {},
            'patients': [],
            'chart_data': {},
            'market_indices': []
        }

    work_df = df.copy()
    if 'Patient_ID' in work_df.columns and 'Client_ID' not in work_df.columns:
        work_df.rename(columns={'Patient_ID': 'Client_ID'}, inplace=True)
        
    for col in ['Client_Name', 'Diagnosis', 'DOB', 'Age', 'Gender', 'Total_Score', 'Responses']:
        if col not in work_df.columns:
            work_df[col] = ''

    work_df['Client_ID'] = work_df['Client_ID'].astype(str).str.strip()
    work_df = work_df[work_df['Client_ID'] != '']
    work_df['Parsed_Date'] = pd.to_datetime(work_df['Date'], errors='coerce')
    work_df = work_df.sort_values(by=['Client_ID', 'Parsed_Date'])

    def normalize_diag(dx_raw):
        s = str(dx_raw).strip()
        if not s or s.lower() in ['nan', 'none', '', 'n/a']:
            return 'General Vestibular'
        sl = s.lower()
        if 'mdds' in sl or 'mal de debarquement' in sl:
            return 'MdDS'
        if 'pppd' in sl or 'persistent postural' in sl:
            return 'PPPD'
        if 'migraine' in sl or 'vm' == sl or 'vestibular migraine' in sl:
            return 'Vestibular Migraine'
        if 'bppv' in sl or 'positional vertigo' in sl:
            return 'BPPV'
        if 'concussion' in sl or 'tbi' in sl:
            return 'Post-Concussion'
        if 'fall' in sl:
            return 'Fall Risk'
        if 'hypofunction' in sl or 'unilateral' in sl or 'bilateral' in sl:
            return 'Vestibular Hypofunction'
        return s.title()

    work_df['Normalized_Cohort'] = work_df['Diagnosis'].apply(normalize_diag)
    
    unique_clients = [c for c in work_df['Client_ID'].unique().tolist() if c]
    all_cohorts = sorted(list(set(work_df['Normalized_Cohort'].unique().tolist())))
    if 'General Vestibular' in all_cohorts and len(all_cohorts) > 1:
        all_cohorts.remove('General Vestibular')
        all_cohorts.append('General Vestibular')
    
    def categorize_instrument(q_name):
        q = str(q_name).lower()
        if any(x in q for x in ['dhi', 'dizziness handicap']):
            return 'DHI'
        if any(x in q for x in ['mdds', 'daily severity', 'stimulus', 'daily log', 'check-in', 'quick log', 'stoplight']):
            return 'MDDS_SCALE'
        if any(x in q for x in ['abc', 'activities-specific', 'balance confidence']):
            return 'ABC'
        if any(x in q for x in ['tsk', 'tampa', 'kinesiophobia']):
            return 'TSK'
        if any(x in q for x in ['hads', 'hospital anxiety']):
            return 'HADS'
        if any(x in q for x in ['ctsib', 'balance test', 'balance-sync', 'equilibrium']):
            return 'CTSIB'
        if any(x in q for x in ['ssq', 'simulator sickness']):
            return 'SSQ'
        if any(x in q for x in ['vss', 'vertigo symptom']):
            return 'VSS'
        return 'OTHER'

    work_df['Instrument'] = work_df['Questionnaire'].apply(categorize_instrument)

    import ast
    inst_tracker = {
        'DHI': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'MDDS_SCALE': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'ABC': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'TSK': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'HADS': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'HADS_A': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'HADS_D': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'CTSIB': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'CTSIB_SOM': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'CTSIB_VIS': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'CTSIB_VEST': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'SSQ': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
        'VSS': {'baselines': [], 'retests': [], 'deltas': [], 'cohort_map': {}},
    }
    
    for c in all_cohorts:
        for k in inst_tracker:
            inst_tracker[k]['cohort_map'][c] = {'baselines': [], 'retests': [], 'deltas': []}

    patient_profiles = []
    retested_clients_count = 0
    improving_clients_count = 0
    stable_clients_count = 0
    flaring_clients_count = 0

    for cid in unique_clients:
        cdf = work_df[work_df['Client_ID'] == cid].copy()
        if cdf.empty:
            continue
        cname = [n for n in cdf['Client_Name'] if str(n).strip() and str(n).lower() != 'nan']
        client_name = cname[-1] if cname else f"Client {cid}"
        cdiag = cdf['Normalized_Cohort'].iloc[-1] if 'Normalized_Cohort' in cdf.columns and not cdf.empty else 'General Vestibular'
        
        earliest_date = str(cdf['Date'].iloc[0]).split(' ')[0] if not cdf.empty else 'N/A'
        latest_date = str(cdf['Date'].iloc[-1]).split(' ')[0] if not cdf.empty else 'N/A'
        total_sessions = len(cdf)
        
        profile = {
            'client_id': cid,
            'client_name': client_name,
            'diagnosis': cdiag,
            'enrolled_date': earliest_date,
            'latest_date': latest_date,
            'total_submissions': total_sessions,
            'instruments': {},
            'overall_status': 'Baseline Active',
            'overall_color': 'gray',
            'has_retest': False
        }

        has_client_retest = False
        client_deltas = []

        for inst_key in ['DHI', 'MDDS_SCALE', 'ABC', 'TSK', 'HADS', 'CTSIB']:
            idf = cdf[cdf['Instrument'] == inst_key]
            if idf.empty:
                continue
                
            scores_with_dates = []
            extra_hads_a = []
            extra_hads_d = []
            extra_som = []
            extra_vis = []
            extra_vest = []

            for _, row in idf.iterrows():
                r_date = str(row['Date']).split(' ')[0]
                total_sc = row.get('Total_Score')
                resp_obj = {}
                try:
                    resp_obj = ast.literal_eval(str(row.get('Responses', '{}')))
                    if not isinstance(resp_obj, dict):
                        resp_obj = {}
                except:
                    resp_obj = {}

                num_score = None
                if inst_key == 'MDDS_SCALE':
                    if 'score' in resp_obj:
                        try: num_score = float(resp_obj['score'])
                        except: pass
                    if num_score is None:
                        try:
                            sc = float(total_sc)
                            num_score = min(10.0, max(0.0, sc / 10.0)) if sc > 10 else sc
                        except: pass
                elif inst_key == 'HADS':
                    ha = resp_obj.get('HADS_Anxiety')
                    hd = resp_obj.get('HADS_Depression')
                    if ha is not None:
                        try: extra_hads_a.append((r_date, float(ha)))
                        except: pass
                    if hd is not None:
                        try: extra_hads_d.append((r_date, float(hd)))
                        except: pass
                    try: num_score = float(total_sc)
                    except: pass
                elif inst_key == 'CTSIB':
                    try:
                        num_score = float(total_sc)
                    except:
                        pass
                    if 'results' in resp_obj and isinstance(resp_obj['results'], dict):
                        res_d = resp_obj['results']
                        if 'som' in res_d and res_d['som'] is not None:
                            try: extra_som.append((r_date, float(res_d['som'])))
                            except: pass
                        if 'vis' in res_d and res_d['vis'] is not None:
                            try: extra_vis.append((r_date, float(res_d['vis'])))
                            except: pass
                        if 'vest' in res_d and res_d['vest'] is not None:
                            try: extra_vest.append((r_date, float(res_d['vest'])))
                            except: pass
                else:
                    try:
                        num_score = float(total_sc)
                    except:
                        pass

                if num_score is not None:
                    scores_with_dates.append((r_date, num_score))

            if scores_with_dates:
                b_date, b_score = scores_with_dates[0]
                l_date, l_score = scores_with_dates[-1]
                is_retested = len(scores_with_dates) > 1
                delta = round(l_score - b_score, 1) if is_retested else 0.0
                lower_is_better = inst_key in ['DHI', 'MDDS_SCALE', 'TSK', 'HADS']
                
                if is_retested:
                    has_client_retest = True
                    profile['has_retest'] = True
                    is_improved = (delta < 0) if lower_is_better else (delta > 0)
                    is_worse = (delta > 0) if lower_is_better else (delta < 0)
                    client_deltas.append(1 if is_improved else (-1 if is_worse else 0))
                    
                    inst_tracker[inst_key]['baselines'].append(b_score)
                    inst_tracker[inst_key]['retests'].append(l_score)
                    inst_tracker[inst_key]['deltas'].append(delta)
                    inst_tracker[inst_key]['cohort_map'][cdiag]['baselines'].append(b_score)
                    inst_tracker[inst_key]['cohort_map'][cdiag]['retests'].append(l_score)
                    inst_tracker[inst_key]['cohort_map'][cdiag]['deltas'].append(delta)
                else:
                    inst_tracker[inst_key]['baselines'].append(b_score)
                    inst_tracker[inst_key]['cohort_map'][cdiag]['baselines'].append(b_score)

                profile['instruments'][inst_key] = {
                    'baseline': round(b_score, 1),
                    'latest': round(l_score, 1),
                    'delta': delta,
                    'delta_abs': abs(delta),
                    'is_retested': is_retested,
                    'lower_is_better': lower_is_better,
                    'improved': (delta < 0) if lower_is_better else (delta > 0) if is_retested else False,
                    'worse': (delta > 0) if lower_is_better else (delta < 0) if is_retested else False,
                    'history': [s[1] for s in scores_with_dates]
                }

            for sub_key, sub_arr in [
                ('HADS_A', extra_hads_a), ('HADS_D', extra_hads_d),
                ('CTSIB_SOM', extra_som), ('CTSIB_VIS', extra_vis), ('CTSIB_VEST', extra_vest)
            ]:
                if sub_arr:
                    sb_score = sub_arr[0][1]
                    sl_score = sub_arr[-1][1]
                    s_retested = len(sub_arr) > 1
                    s_delta = round(sl_score - sb_score, 1) if s_retested else 0.0
                    if s_retested:
                        inst_tracker[sub_key]['baselines'].append(sb_score)
                        inst_tracker[sub_key]['retests'].append(sl_score)
                        inst_tracker[sub_key]['deltas'].append(s_delta)
                        inst_tracker[sub_key]['cohort_map'][cdiag]['baselines'].append(sb_score)
                        inst_tracker[sub_key]['cohort_map'][cdiag]['retests'].append(sl_score)
                        inst_tracker[sub_key]['cohort_map'][cdiag]['deltas'].append(s_delta)
                    else:
                        inst_tracker[sub_key]['baselines'].append(sb_score)
                        inst_tracker[sub_key]['cohort_map'][cdiag]['baselines'].append(sb_score)

        if has_client_retest:
            retested_clients_count += 1
            avg_dir = sum(client_deltas) / len(client_deltas) if client_deltas else 0
            if avg_dir > 0.2:
                improving_clients_count += 1
                profile['overall_status'] = 'Improving'
                profile['overall_color'] = 'green'
            elif avg_dir < -0.2:
                flaring_clients_count += 1
                profile['overall_status'] = 'Flare / Burden'
                profile['overall_color'] = 'red'
            else:
                stable_clients_count += 1
                profile['overall_status'] = 'Stable'
                profile['overall_color'] = 'yellow'
        else:
            profile['overall_status'] = 'Baseline Active'
            profile['overall_color'] = 'gray'

        patient_profiles.append(profile)

    patient_profiles.sort(key=lambda x: (0 if x['has_retest'] else 1, x['diagnosis'], x['client_id']))

    def calc_inst_stats(inst_dict):
        b = inst_dict['baselines']
        r = inst_dict['retests']
        d = inst_dict['deltas']
        b_mean = round(float(sum(b)/len(b)), 1) if len(b) > 0 else None
        r_mean = round(float(sum(r)/len(r)), 1) if len(r) > 0 else None
        d_mean = round(float(sum(d)/len(d)), 1) if len(d) > 0 else None
        pct_chg = round(((r_mean - b_mean) / b_mean * 100), 1) if (b_mean and r_mean is not None and b_mean != 0) else None
        return {
            'baseline_mean': b_mean,
            'retest_mean': r_mean,
            'delta_mean': d_mean,
            'pct_change': pct_chg,
            'total_tested': len(b),
            'total_retested': len(r)
        }

    global_stats = {}
    for k in inst_tracker:
        global_stats[k] = calc_inst_stats(inst_tracker[k])

    cohort_stats = {}
    for c in all_cohorts:
        cohort_stats[c] = {
            'total_clients': sum(1 for p in patient_profiles if p['diagnosis'] == c),
            'retested_clients': sum(1 for p in patient_profiles if p['diagnosis'] == c and p['has_retest']),
            'instruments': {}
        }
        for k in inst_tracker:
            cohort_stats[c]['instruments'][k] = calc_inst_stats(inst_tracker[k]['cohort_map'][c])

    tot_clients = len(unique_clients)
    retest_pct = round(retested_clients_count / tot_clients * 100) if tot_clients else 0
    recovery_pct = round(improving_clients_count / retested_clients_count * 100) if retested_clients_count else 100

    summary = {
        'total_clients': tot_clients,
        'total_submissions': len(work_df),
        'total_cohorts': len(all_cohorts),
        'retested_clients': retested_clients_count,
        'retest_rate': retest_pct,
        'recovery_rate': recovery_pct,
        'improving_clients': improving_clients_count,
        'stable_clients': stable_clients_count,
        'flaring_clients': flaring_clients_count,
        
        'dhi_baseline_mean': global_stats['DHI']['baseline_mean'],
        'dhi_latest_mean': global_stats['DHI']['retest_mean'],
        'dhi_delta': global_stats['DHI']['delta_mean'],
        'dhi_pct_change': global_stats['DHI']['pct_change'],

        'mdds_baseline_mean': global_stats['MDDS_SCALE']['baseline_mean'],
        'mdds_latest_mean': global_stats['MDDS_SCALE']['retest_mean'],
        'mdds_delta': global_stats['MDDS_SCALE']['delta_mean'],
        'mdds_pct_change': global_stats['MDDS_SCALE']['pct_change'],

        'balance_baseline_mean': global_stats['CTSIB']['baseline_mean'],
        'balance_latest_mean': global_stats['CTSIB']['retest_mean'],
        'balance_delta': global_stats['CTSIB']['delta_mean'],
        'balance_pct_change': global_stats['CTSIB']['pct_change'],

        'abc_baseline_mean': global_stats['ABC']['baseline_mean'],
        'abc_latest_mean': global_stats['ABC']['retest_mean'],
        'abc_delta': global_stats['ABC']['delta_mean'],
    }

    market_indices = [
        {
            'symbol': '$VHI',
            'name': 'Vestibular Handicap Index',
            'instrument': 'DHI (0–100)',
            'baseline': summary['dhi_baseline_mean'] or 54.0,
            'current': summary['dhi_latest_mean'] or (summary['dhi_baseline_mean'] or 54.0),
            'delta': summary['dhi_delta'] or 0.0,
            'pct_change': summary['dhi_pct_change'] or 0.0,
            'improving': (summary['dhi_delta'] or 0) < 0,
            'status': 'Bullish (Disability Dropping)' if (summary['dhi_delta'] or 0) < 0 else 'Neutral',
            'color': 'emerald' if (summary['dhi_delta'] or 0) < 0 else 'slate'
        },
        {
            'symbol': '$MSI',
            'name': 'MdDS Symptom Index',
            'instrument': 'Severity Scale (0–10)',
            'baseline': summary['mdds_baseline_mean'] or 6.5,
            'current': summary['mdds_latest_mean'] or (summary['mdds_baseline_mean'] or 6.5),
            'delta': summary['mdds_delta'] or 0.0,
            'pct_change': summary['mdds_pct_change'] or 0.0,
            'improving': (summary['mdds_delta'] or 0) < 0,
            'status': 'Bullish (Symptom Attenuation)' if (summary['mdds_delta'] or 0) < 0 else 'Neutral',
            'color': 'emerald' if (summary['mdds_delta'] or 0) < 0 else 'slate'
        },
        {
            'symbol': '$GBEI',
            'name': 'Global Balance Equilibrium Index',
            'instrument': 'CTSIB Composite (%)',
            'baseline': summary['balance_baseline_mean'] or 68.0,
            'current': summary['balance_latest_mean'] or (summary['balance_baseline_mean'] or 68.0),
            'delta': summary['balance_delta'] or 0.0,
            'pct_change': summary['balance_pct_change'] or 0.0,
            'improving': (summary['balance_delta'] or 0) > 0,
            'status': 'Bullish (Stability Expanding)' if (summary['balance_delta'] or 0) > 0 else 'Neutral',
            'color': 'emerald' if (summary['balance_delta'] or 0) > 0 else 'slate'
        },
        {
            'symbol': '$BCI',
            'name': 'Balance Confidence Index',
            'instrument': 'ABC Scale (%)',
            'baseline': summary['abc_baseline_mean'] or 52.0,
            'current': summary['abc_latest_mean'] or (summary['abc_baseline_mean'] or 52.0),
            'delta': summary['abc_delta'] or 0.0,
            'pct_change': global_stats['ABC']['pct_change'] or 0.0,
            'improving': (summary['abc_delta'] or 0) > 0,
            'status': 'Bullish (Confidence Gain)' if (summary['abc_delta'] or 0) > 0 else 'Neutral',
            'color': 'emerald' if (summary['abc_delta'] or 0) > 0 else 'slate'
        }
    ]

    return {
        'summary': summary,
        'cohort_list': ['All Cohorts'] + all_cohorts,
        'global_stats': global_stats,
        'cohort_stats': cohort_stats,
        'patients': patient_profiles,
        'market_indices': market_indices
    }

@app.route('/portfolio')
@app.route('/analytics')
@app.route('/provider/analytics')
def global_analytics_portfolio():
    if not session.get('provider_authenticated'):
        return redirect(url_for('provider_login'))
    try:
        download_excel_from_onedrive(DATA_FILE)
    except Exception as e:
        print("Warning: Could not fetch from OneDrive.", e)
    df = pd.read_excel(DATA_FILE) if os.path.exists(DATA_FILE) else pd.DataFrame()
    analytics_data = get_global_cohort_analytics(df)
    return render_template('global_portfolio.html', analytics=analytics_data)

@app.route('/analytics/items')
@app.route('/item-intelligence')
@app.route('/provider/item-intelligence')
def item_level_analytics():
    if not session.get('provider_authenticated'):
        return redirect(url_for('provider_login'))
    try:
        download_excel_from_onedrive(DATA_FILE)
    except Exception as e:
        print("Warning: Could not fetch from OneDrive.", e)
    df = pd.read_excel(DATA_FILE) if os.path.exists(DATA_FILE) else pd.DataFrame()
    item_data = analyze_item_level_telemetry(df)
    return render_template('item_analytics.html', analytics=item_data)

@app.route('/log')
@app.route('/checkin')
def mobile_quick_log():
    return render_template('mobile_quick_log.html')

@app.route('/api/quick_log', methods=['POST'])
def api_quick_log():
    data = request.get_json(silent=True) or {}
    client_id = str(data.get('client_id', '')).strip()
    if not client_id:
        return jsonify({"error": "Missing client_id"}), 400
        
    try:
        score = float(data.get('score', 0.0))
    except (ValueError, TypeError):
        score = 0.0
        
    color = str(data.get('color', 'green')).lower()
    session_type = str(data.get('session_type', 'Post-OPK Generator'))
    notes = str(data.get('notes', ''))
    
    diagnosis = 'MdDS'
    dob, age, gender = '', '', ''
    try:
        download_excel_from_onedrive(DATA_FILE)
        if os.path.exists(DATA_FILE):
            df = pd.read_excel(DATA_FILE).fillna('')
            mask = df['Client_ID'].astype(str) == client_id
            client_rows = df[mask]
            if not client_rows.empty:
                last_row = client_rows.iloc[-1]
                diagnosis = last_row.get('Diagnosis', 'MdDS') or 'MdDS'
                dob = last_row.get('DOB', '')
                age = last_row.get('Age', '')
                gender = last_row.get('Gender', '')
    except Exception as e:
        print(f"Error fetching demographics for quick log: {e}")
        
    questionnaire_name = f"Stimulus Log - {session_type}"
    extra_responses = {
        "session_type": session_type,
        "score": score,
        "color": color,
        "notes": notes,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    save_submission(client_id, diagnosis, dob, age, gender, questionnaire_name, score, extra_responses)
    return jsonify({
        "success": True,
        "client_id": client_id,
        "score": score,
        "color": color,
        "timestamp": extra_responses["timestamp"]
    })

@app.route('/api/telemetry/generator-session', methods=['GET', 'POST', 'OPTIONS'])
@app.route('/api/protocol/telemetry', methods=['GET', 'POST', 'OPTIONS'])
def api_generator_telemetry():
    if request.method == 'OPTIONS':
        resp = jsonify({"status": "ok"})
        resp.headers['Access-Control-Allow-Origin'] = '*'
        resp.headers['Access-Control-Allow-Methods'] = 'POST, GET, OPTIONS'
        resp.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
        return resp, 200

    if request.method == 'GET':
        client_id = request.args.get('client_id', '').strip()
        conn = get_db_connection()
        c = conn.cursor()
        if client_id:
            c.execute('SELECT * FROM client_generator_telemetry WHERE client_id = ? ORDER BY id DESC LIMIT 50', (client_id,))
        else:
            c.execute('SELECT * FROM client_generator_telemetry ORDER BY id DESC LIMIT 100')
        rows = [dict(r) for r in c.fetchall()]
        conn.close()
        resp = jsonify({"success": True, "count": len(rows), "telemetry": rows})
        resp.headers['Access-Control-Allow-Origin'] = '*'
        return resp

    # POST payload ingestion
    data = request.get_json(silent=True) or {}
    client_id = str(data.get('client_id', '')).strip()
    if not client_id:
        resp = jsonify({"error": "Missing client_id"})
        resp.headers['Access-Control-Allow-Origin'] = '*'
        return resp, 400

    client_name = str(data.get('client_name', '')).strip()
    diagnosis = str(data.get('diagnosis', 'MdDS')).strip()
    generator_version = str(data.get('generator_version', '1.0')).strip()
    device_os = str(data.get('device_os', '')).strip()
    event_type = str(data.get('event_type', 'SESSION_COMPLETED')).strip()
    timestamp = str(data.get('timestamp', datetime.now().strftime("%Y-%m-%d %H:%M:%S"))).strip()
    
    parameters = data.get('parameters', {})
    full_state = data.get('full_generator_state', {})
    if isinstance(full_state, dict) and full_state:
        if not parameters or not isinstance(parameters, dict):
            parameters = dict(full_state)
        else:
            for k, v in full_state.items():
                if k not in parameters or not parameters[k]:
                    parameters[k] = v
            parameters['full_generator_state'] = full_state
            
    telemetry = data.get('telemetry', {})
    
    params_json = json.dumps(parameters) if isinstance(parameters, dict) else str(parameters)
    telemetry_json = json.dumps(telemetry) if isinstance(telemetry, dict) else str(telemetry)

    conn = get_db_connection()
    c = conn.cursor()
    # 1. Store in client_generator_telemetry log
    c.execute('''
        INSERT INTO client_generator_telemetry 
        (client_id, client_name, diagnosis, generator_version, device_os, event_type, parameters_json, telemetry_json, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (client_id, client_name, diagnosis, generator_version, device_os, event_type, params_json, telemetry_json, timestamp))
    
    # 2. Update protocols table with latest active parameters
    c.execute('''
        INSERT INTO protocols (client_id, settings_json, last_updated)
        VALUES (?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(client_id) DO UPDATE SET
            settings_json = excluded.settings_json,
            last_updated = CURRENT_TIMESTAMP
    ''', (client_id, params_json))
    
    conn.commit()
    conn.close()

    # 3. If a completed session, log into responses / master Excel via save_submission
    if event_type == 'SESSION_COMPLETED':
        duration = telemetry.get('session_duration_sec', 0) if isinstance(telemetry, dict) else 0
        grounded = telemetry.get('reverse_grounding_adhered', True) if isinstance(telemetry, dict) else True
        motion_info = parameters.get('protocol_motion', {}) if isinstance(parameters, dict) else {}
        vec_name = motion_info.get('vector_name', 'Multi-Vector')
        vel_dps = motion_info.get('velocity_dps', 0)
        
        q_name = f"VR Generator Session - {vec_name} ({vel_dps}°/s)"
        extra_resp = {
            "Client Name": client_name,
            "generator_version": generator_version,
            "event_type": event_type,
            "duration_sec": duration,
            "reverse_grounding": "Completed (⚖️ Grounded)" if grounded else "Immediate (⚡ No Ground)",
            "vector": vec_name,
            "velocity_dps": vel_dps,
            "parameters": parameters,
            "telemetry": telemetry,
            "timestamp": timestamp
        }
        try:
            save_submission(client_id, diagnosis, '', '', '', q_name, vel_dps, extra_resp)
        except Exception as ex:
            print(f"Error saving generator session to master submission ledger: {ex}")

    resp = jsonify({
        "success": True,
        "client_id": client_id,
        "event_type": event_type,
        "timestamp": timestamp,
        "message": "Telemetry received, persisted and synced successfully."
    })
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp, 200

@app.route('/api/client-protocol/<client_id>', methods=['GET', 'OPTIONS'])
def api_get_client_protocol(client_id):
    if request.method == 'OPTIONS':
        resp = jsonify({"status": "ok"})
        resp.headers['Access-Control-Allow-Origin'] = '*'
        resp.headers['Access-Control-Allow-Methods'] = 'GET, OPTIONS'
        resp.headers['Access-Control-Allow-Headers'] = 'Content-Type'
        return resp, 200

    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT settings_json, last_updated FROM protocols WHERE client_id = ?', (client_id,))
    row = c.fetchone()
    
    c.execute('SELECT * FROM client_generator_telemetry WHERE client_id = ? ORDER BY id DESC LIMIT 1', (client_id,))
    telem_row = c.fetchone()
    conn.close()

    params = {}
    last_updated = None
    if row and row['settings_json']:
        try:
            params = json.loads(row['settings_json'])
            last_updated = row['last_updated']
        except:
            params = {}

    latest_telemetry = dict(telem_row) if telem_row else None

    resp = jsonify({
        "success": True,
        "client_id": client_id,
        "parameters": params,
        "last_updated": last_updated,
        "latest_telemetry": latest_telemetry
    })
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp

def get_client_active_exercises(client_id, fallback_diagnosis=None):
    init_assignments_db()
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''SELECT * FROM prescribed_exercises 
                 WHERE client_id = ? AND status = 'ACTIVE' 
                 ORDER BY id DESC LIMIT 1''', (str(client_id),))
    row = c.fetchone()
    conn.close()

    master_by_id = {ex['id']: ex for ex in CLINICAL_EXERCISES_MASTER}

    if row:
        presc = dict(row)
        try:
            ex_items = json.loads(presc['exercises_json'])
        except Exception:
            ex_items = []

        enriched_exercises = []
        for item in ex_items:
            ex_id = item.get('exercise_id')
            master = master_by_id.get(ex_id, {})
            enriched_exercises.append({
                'exercise_id': ex_id,
                'name': item.get('name') or master.get('name', 'Custom Exercise'),
                'category': master.get('category', 'general'),
                'category_info': CLINICAL_EXERCISE_CATEGORIES.get(master.get('category', ''), {'title': 'General Vestibular', 'icon': 'fa-dumbbell', 'color': 'teal'}),
                'description': master.get('description', ''),
                'custom_dosage': item.get('custom_dosage') or item.get('dosage') or master.get('default_dosage', ''),
                'frequency': item.get('frequency') or master.get('frequency', 'Daily'),
                'position': item.get('position') or master.get('position', 'Sitting / Standing'),
                'surface': item.get('surface') or master.get('surface', 'Firm'),
                'notes': item.get('notes', ''),
                'video_url': item.get('video_url') or master.get('video_url', 'https://zero-out-method.com/vest-train/')
            })

        presc['exercises'] = enriched_exercises
        presc['is_prescribed'] = True
        return presc

    # If no prescription saved yet, check if fallback diagnosis matches standard preset
    if fallback_diagnosis and fallback_diagnosis in CLINICAL_PRESET_PROTOCOLS:
        preset = CLINICAL_PRESET_PROTOCOLS[fallback_diagnosis]
        enriched_exercises = []
        for item in preset['exercises']:
            ex_id = item.get('exercise_id')
            master = master_by_id.get(ex_id, {})
            enriched_exercises.append({
                'exercise_id': ex_id,
                'name': master.get('name', 'Custom Exercise'),
                'category': master.get('category', 'general'),
                'category_info': CLINICAL_EXERCISE_CATEGORIES.get(master.get('category', ''), {'title': 'General Vestibular', 'icon': 'fa-dumbbell', 'color': 'teal'}),
                'description': master.get('description', ''),
                'custom_dosage': item.get('custom_dosage') or master.get('default_dosage', ''),
                'frequency': master.get('frequency', 'Daily'),
                'position': master.get('position', 'Sitting / Standing'),
                'surface': master.get('surface', 'Firm'),
                'notes': item.get('notes', ''),
                'video_url': master.get('video_url', 'https://zero-out-method.com/vest-train/')
            })
        return {
            'client_id': str(client_id),
            'prescription_title': f"{fallback_diagnosis} Suggested Baseline Home Protocol",
            'diagnosis': fallback_diagnosis,
            'notes': f"Recommended home exercises tailored for {fallback_diagnosis}. Prescribed by Brian Werner, PT, MPT.",
            'prescribed_by': 'Brian Werner, PT, MPT',
            'prescribed_date': datetime.now().strftime('%Y-%m-%d'),
            'status': 'SUGGESTED',
            'is_prescribed': False,
            'exercises': enriched_exercises
        }

    return {
        'client_id': str(client_id),
        'prescription_title': 'Home Exercise Program',
        'diagnosis': fallback_diagnosis or 'Vestibular',
        'notes': 'Consult with Brian Werner, PT, MPT for your personalized home exercise regimen.',
        'prescribed_by': 'Brian Werner, PT, MPT',
        'prescribed_date': datetime.now().strftime('%Y-%m-%d'),
        'status': 'NONE',
        'is_prescribed': False,
        'exercises': []
    }

@app.route('/api/client-exercises/<client_id>', methods=['GET', 'OPTIONS'])
def api_get_client_exercises(client_id):
    if request.method == 'OPTIONS':
        resp = jsonify({"status": "ok"})
        resp.headers['Access-Control-Allow-Origin'] = '*'
        resp.headers['Access-Control-Allow-Methods'] = 'GET, OPTIONS'
        resp.headers['Access-Control-Allow-Headers'] = 'Content-Type'
        return resp, 200

    presc = get_client_active_exercises(client_id)
    resp = jsonify({
        "success": True,
        "client_id": client_id,
        "prescription": presc,
        "categories": CLINICAL_EXERCISE_CATEGORIES,
        "presets_available": list(CLINICAL_PRESET_PROTOCOLS.keys())
    })
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp, 200

@app.route('/provider/prescribe-exercises/<client_id>', methods=['GET', 'POST'])
def provider_prescribe_exercises(client_id):
    if not (session.get('provider_authenticated') or session.get('provider_logged_in')):
        return redirect(url_for('provider_login'))

    conn = get_db_connection()
    c = conn.cursor()

    client_name = f"Client {client_id}"
    diagnosis = "PPPD"
    dob = ""
    try:
        if os.path.exists(DATA_FILE):
            df = pd.read_excel(DATA_FILE).fillna('')
            if 'Client_ID' in df.columns:
                c_rows = df[df['Client_ID'].astype(str).str.strip() == str(client_id).strip()]
                if not c_rows.empty:
                    if 'Client_Name' in c_rows.columns and c_rows.iloc[-1]['Client_Name']:
                        client_name = str(c_rows.iloc[-1]['Client_Name'])
                    if 'Diagnosis' in c_rows.columns and c_rows.iloc[-1]['Diagnosis']:
                        diagnosis = str(c_rows.iloc[-1]['Diagnosis'])
                    if 'DOB' in c_rows.columns and c_rows.iloc[-1]['DOB']:
                        dob = str(c_rows.iloc[-1]['DOB'])
    except Exception as e:
        print("Error fetching client details for prescriber:", e)

    if request.method == 'POST':
        data = request.get_json(silent=True) or request.form
        title = str(data.get('prescription_title') or f"{diagnosis} Home Exercise Program").strip()
        notes = str(data.get('notes') or '').strip()
        prescribed_by = str(data.get('prescribed_by') or "Brian Werner, PT, MPT").strip()
        prescribed_date = str(data.get('prescribed_date') or datetime.now().strftime('%Y-%m-%d')).strip()
        
        exercises = []
        if isinstance(data.get('exercises'), list):
            exercises = data.get('exercises')
        elif 'exercises_json' in data and data.get('exercises_json'):
            try:
                exercises = json.loads(data.get('exercises_json'))
            except:
                exercises = []
        else:
            selected_ids = request.form.getlist('selected_exercises')
            for ex_id in selected_ids:
                dosage = request.form.get(f"dosage_{ex_id}", "")
                ex_notes = request.form.get(f"notes_{ex_id}", "")
                frequency = request.form.get(f"freq_{ex_id}", "")
                surface = request.form.get(f"surface_{ex_id}", "")
                position = request.form.get(f"position_{ex_id}", "")
                exercises.append({
                    "exercise_id": ex_id,
                    "custom_dosage": dosage,
                    "frequency": frequency,
                    "surface": surface,
                    "position": position,
                    "notes": ex_notes
                })

        exercises_json_str = json.dumps(exercises)

        c.execute("UPDATE prescribed_exercises SET status = 'SUPERSEDED' WHERE client_id = ?", (str(client_id),))
        c.execute('''INSERT INTO prescribed_exercises 
                     (client_id, prescription_title, diagnosis, exercises_json, notes, prescribed_by, prescribed_date, status)
                     VALUES (?, ?, ?, ?, ?, ?, ?, 'ACTIVE')''',
                  (str(client_id), title, diagnosis, exercises_json_str, notes, prescribed_by, prescribed_date))
        conn.commit()

        # Build clinical document and upload to OneDrive
        doc_lines = [
            "=" * 60,
            "THE ZERO ØUT METHOD™ - CLINICAL HOME EXERCISE PRESCRIPTION",
            "The Werner Institute · Brian Werner, PT, MPT",
            "=" * 60,
            f"Client ID: {client_id}",
            f"Client Name: {client_name}",
            f"Diagnosis: {diagnosis}",
            f"Date Prescribed: {prescribed_date}",
            f"Prescribed By: {prescribed_by}",
            f"Prescription Title: {title}",
            "-" * 60,
            "PRESCRIBED EXERCISES & DOSAGE PROTOCOL:",
            ""
        ]
        master_by_id = {ex['id']: ex for ex in CLINICAL_EXERCISES_MASTER}
        for i, ex in enumerate(exercises, 1):
            mid = master_by_id.get(ex.get('exercise_id'), {})
            doc_lines.append(f"{i}. {mid.get('name', ex.get('exercise_id'))}")
            doc_lines.append(f"   Category: {mid.get('category', '').title()}")
            doc_lines.append(f"   Dosage: {ex.get('custom_dosage') or mid.get('default_dosage', '')}")
            if ex.get('frequency') or mid.get('frequency'):
                doc_lines.append(f"   Frequency: {ex.get('frequency') or mid.get('frequency')}")
            if ex.get('position') or mid.get('position'):
                doc_lines.append(f"   Position: {ex.get('position') or mid.get('position')}")
            if ex.get('surface') or mid.get('surface'):
                doc_lines.append(f"   Surface: {ex.get('surface') or mid.get('surface')}")
            if ex.get('notes'):
                doc_lines.append(f"   Clinical Notes & Precautions: {ex.get('notes')}")
            doc_lines.append(f"   Technique Instructions: {mid.get('description', '')}")
            doc_lines.append(f"   Video / Guide URL: {mid.get('video_url', '')}")
            doc_lines.append("")

        if notes:
            doc_lines.append("-" * 60)
            doc_lines.append(f"OVERALL CLINICAL NOTES:\n{notes}\n")

        doc_lines.append("=" * 60)
        doc_lines.append("Copyright © 2026 Brian Werner, PT, MPT. All Rights Reserved. Patent Pending.")

        doc_content = "\n".join(doc_lines)

        import tempfile
        temp_dir = tempfile.gettempdir()
        filename = f"{client_id}_Home_Exercise_Prescription_{datetime.now().strftime('%Y%m%d')}.txt"
        local_path = os.path.join(temp_dir, filename)
        with open(local_path, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        try:
            parts = client_name.split(' ', 1)
            first_name = parts[0]
            last_name = parts[1] if len(parts) > 1 else client_id
            upload_client_document_to_onedrive(local_path, filename, last_name, first_name, dob)
        except Exception as ex_sync:
            print(f"Non-fatal OneDrive exercise prescription upload sync warning: {ex_sync}")

        conn.close()

        if request.is_json:
            return jsonify({"success": True, "message": "Home Exercise Prescription saved and synced to OneDrive.", "prescription_title": title})

        return redirect(url_for('provider_prescribe_exercises', client_id=client_id, success="Prescription saved and assigned to client dashboard successfully!"))

    active_presc = get_client_active_exercises(client_id, fallback_diagnosis=diagnosis)
    conn.close()

    success_msg = request.args.get('success', '')

    return render_template('prescribe_exercises.html',
                           client_id=client_id,
                           client_name=client_name,
                           diagnosis=diagnosis,
                           active_presc=active_presc,
                           exercise_master=CLINICAL_EXERCISES_MASTER,
                           exercise_categories=CLINICAL_EXERCISE_CATEGORIES,
                           exercise_presets=CLINICAL_PRESET_PROTOCOLS,
                           success=success_msg)


@app.route('/assign')
def assign_form():
    if not session.get('provider_authenticated'):
        return redirect(url_for('provider_login'))
    return render_template('assign.html')

def save_submission(client_id, diagnosis, dob, age, gender, questionnaire, total_score, responses):
    try:
        download_excel_from_onedrive(DATA_FILE)
    except Exception as e:
        print("Failed to download from OneDrive, using local or creating new.", e)

    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=['Client_ID', 'Client_Name', 'Diagnosis', 'Date', 'DOB', 'Age', 'Gender', 'Questionnaire', 'Total_Score', 'Responses'])
    else:
        try:
            df = pd.read_excel(DATA_FILE)
        except Exception as e:
            print(f'Corrupted Excel file: {e}')
            os.rename(DATA_FILE, DATA_FILE + '.corrupted.bak')
            df = pd.DataFrame(columns=['Client_ID', 'Client_Name', 'Diagnosis', 'Date', 'DOB', 'Age', 'Gender', 'Questionnaire', 'Total_Score', 'Responses'])

    if 'Patient_ID' in df.columns and 'Client_ID' not in df.columns:
        df.rename(columns={'Patient_ID': 'Client_ID'}, inplace=True)
        
    if 'Client_Name' not in df.columns:
        df.insert(1, 'Client_Name', '')
    
    df['Client_Name'] = df['Client_Name'].astype(object)

    # Determine Client_Name
    client_name = ""
    # 1. Check if we already have this client's name in the DB
    existing_names = df[(df['Client_ID'] == str(client_id)) & (df['Client_Name'].notna()) & (df['Client_Name'] != "")]
    if not existing_names.empty:
        client_name = existing_names.iloc[0]['Client_Name']
        
    # 2. If the current form has a name provided, use it (and update all previous rows for this client)
    if 'Client Name' in responses:
        client_name = responses['Client Name']
        # Update existing rows for this client to retroactively apply the name
        df.loc[df['Client_ID'] == str(client_id), 'Client_Name'] = client_name
        
    new_row = {
        'Client_ID': client_id,
        'Client_Name': client_name,
        'Diagnosis': diagnosis,
        'Date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'DOB': dob,
        'Age': age,
        'Gender': gender,
        'Questionnaire': questionnaire,
        'Total_Score': total_score,
        'Responses': str(responses)
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_excel(DATA_FILE, index=False)

    try:
        upload_excel_to_onedrive(DATA_FILE)
    except Exception as e:
        print("Failed to upload to OneDrive.", e)

def handle_next_form(request_form):
    remaining = request_form.get('remaining_forms', '')
    
    # Filter out empty entries and any 'demographics' entry to prevent looping back to demographics
    forms_list = [f.strip() for f in remaining.split(',') if f.strip() and f.strip() != 'demographics']
    
    # Save progress automatically in assignments.db
    token = session.get('client_token')
    if token:
        try:
            conn = sqlite3.connect(DB_FILE)
            c = conn.cursor()
            clean_remaining = ','.join(forms_list)
            new_forms_state = f"bypass_demo,{clean_remaining}" if (clean_remaining and clean_remaining != 'dashboard_return') else ""
            c.execute("UPDATE assignments SET forms=? WHERE token=?", (new_forms_state, token))
            conn.commit()
            conn.close()
        except Exception as e:
            print("Failed to save progress in DB:", e)
            
    if remaining == 'dashboard_return' or (forms_list and forms_list[0] == 'dashboard_return'):
        return redirect(url_for('client_dashboard'))
        
    if forms_list:
        next_form = forms_list[0]
        next_rem = ','.join(forms_list[1:])
        return redirect(url_for(f'form_{next_form}', 
            client_id=request_form.get('client_id'), 
            diagnosis=request_form.get('diagnosis'),
            dob=request_form.get('dob'), 
            age=request_form.get('age'), 
            gender=request_form.get('gender'),
            remaining_forms=next_rem))
    
    # If no remaining forms, they are completely done! Send notification to provider.
    client_id = request_form.get('client_id', 'Unknown Client')
    send_completion_notification(client_id)
    if client_id and client_id != 'Unknown Client':
        session['client_authenticated'] = True
        session['logged_in_client_id'] = str(client_id)
    
    return redirect(url_for('success', client_id=client_id))

def get_template_args(req):
    args = {
        'client_id': req.args.get('client_id') or req.form.get('client_id', ''),
        'diagnosis': req.args.get('diagnosis') or req.form.get('diagnosis', ''),
        'dob': req.args.get('dob') or req.form.get('dob', ''),
        'age': req.args.get('age') or req.form.get('age', ''),
        'gender': req.args.get('gender') or req.form.get('gender', ''),
        'remaining_forms': req.args.get('remaining_forms') or req.form.get('remaining_forms', ''),
        'lang': session.get('lang', 'en')
    }
    return args

def send_pdf_receipt(to_email, pdf_bytes, form_name):
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        print("SMTP password not set. Skipping email.")
        return

    msg = EmailMessage()
    msg['Subject'] = f"Your signed {form_name} receipt"
    msg['From'] = smtp_username
    msg['To'] = to_email
    
    msg.set_content(f"Thank you for completing the {form_name}. Attached is a PDF copy of your signed agreement for your records.")
    
    msg.add_attachment(pdf_bytes, maintype='application', subtype='pdf', filename=f"{form_name.replace(' ', '_')}.pdf")

    try:
        with smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=10) as server:
            server.login(smtp_username, smtp_password)
            server.send_message(msg)
        server.quit()
        print(f"PDF Receipt sent successfully to {to_email} for {form_name}")
    except Exception as e:
        print(f"Failed to send PDF receipt: {e}")

def send_assignment_email(to_email, short_link, personal_note="", base_url=None):
    if not base_url:
        base_url = get_production_base_url()
        
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        print("SMTP password not set. Skipping email.")
        return False

    msg = EmailMessage()
    msg['Subject'] = 'Welcome to The Werner Institute - Required Clinical Forms'
    msg['From'] = smtp_username
    msg['To'] = to_email
    
    note_html = ""
    if personal_note.strip():
        note_html = f"""
        <div style="background-color: #fffbeb; border-left: 4px solid #f59e0b; padding: 15px; margin: 15px 0;">
            <p style="margin: 0 0 5px 0; color: #b45309;"><strong>Note from your coach:</strong></p>
            <p style="margin: 0; color: #92400e;">{personal_note}</p>
        </div>
        """

    html_content = f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6; max-width: 600px; margin: 0 auto; padding: 20px;">
        <h2 style="color: #0d9488; border-bottom: 2px solid #0d9488; padding-bottom: 10px;">The Werner Institute</h2>
        <p>Hello,</p>
        <p>Welcome to <strong>The Werner Institute</strong> and the <strong>Zero Øut Method™</strong>.</p>
        <p>Your coach has assigned you a set of secure digital clinical forms to complete prior to your consultation.</p>
        <p style="background-color: #f0fdfa; padding: 10px; border-left: 3px solid #0d9488; color: #0f766e; font-size: 0.95em;">
            <strong>Medical Documents & Letters:</strong> If you have letters from your Consultant Neurologist, MRI/CT scans, or test reports, you will be prompted to securely upload them directly into your clinical file so they can be reviewed.
        </p>
        {note_html}
        <div style="background-color: #f3f4f6; border-left: 4px solid #0d9488; padding: 18px; margin: 20px 0; border-radius: 4px;">
            <p style="margin: 0 0 10px 0; font-weight: bold; color: #1e293b;">Please click the secure button below to begin:</p>
            <p style="margin: 0;"><a href="{short_link}" style="background-color: #0d9488; color: #ffffff; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block; font-size: 15px;">Start Questionnaires &rarr;</a></p>
        </div>
        <p style="font-size: 0.9em; color: #64748b; margin-top: 15px;">If the button above does not open, copy and paste this link into your web browser:<br><a href="{short_link}" style="color: #0d9488;">{short_link}</a></p>
        
        <!-- Consultation & Follow-up Scheduling Links -->
        <div style="background-color: #f0fdfa; border: 1px solid #ccfbf1; border-radius: 8px; padding: 15px; margin-top: 20px;">
            <h3 style="margin: 0 0 8px 0; font-size: 14px; color: #0f766e; text-transform: uppercase; letter-spacing: 0.5px;">Appointment Scheduling & Consultations</h3>
            <p style="margin: 0 0 10px 0; font-size: 13px; color: #334155;">You can book or manage your clinical sessions directly online:</p>
            <table role="presentation" border="0" cellpadding="0" cellspacing="0" style="width: 100%; max-width: 480px;">
                <tr>
                    <td style="padding: 4px 6px 4px 0;">
                        <a href="https://calendly.com/werner-institute/new-consultation" style="background-color: #0f766e; color: #ffffff; padding: 8px 14px; text-decoration: none; border-radius: 5px; font-size: 12px; font-weight: bold; display: inline-block;">Schedule Initial Evaluation</a>
                    </td>
                    <td style="padding: 4px 0 4px 6px;">
                        <a href="https://calendly.com/werner-institute/60min" style="background-color: #0284c7; color: #ffffff; padding: 8px 14px; text-decoration: none; border-radius: 5px; font-size: 12px; font-weight: bold; display: inline-block;">Schedule Weekly Consult</a>
                    </td>
                </tr>
            </table>
        </div>

        <!-- Payment & Remittance Options -->
        <div style="background-color: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-top: 20px;">
            <h3 style="margin: 0 0 8px 0; font-size: 14px; color: #0f766e; text-transform: uppercase; letter-spacing: 0.5px;">💳 Session Payment & Remittance Options</h3>
            <p style="margin: 0 0 10px 0; font-size: 13px; color: #334155; line-height: 1.5;">
                Consultation fees and session packages can be remitted securely via any of the following methods:
            </p>
            <table role="presentation" border="0" cellpadding="0" cellspacing="0" style="width: 100%; border-collapse: collapse; font-size: 13px;">
                <tr style="border-bottom: 1px solid #e2e8f0;">
                    <td style="padding: 6px 4px; font-weight: bold; color: #0284c7; width: 85px;">Venmo:</td>
                    <td style="padding: 6px 4px; color: #1e293b;">
                        <a href="https://venmo.com/u/B-WERNER1022" style="color: #0284c7; text-decoration: none; font-weight: bold;">@B-WERNER1022</a> 
                        <span style="color: #64748b; font-size: 11px;">(Tap to open Venmo)</span>
                    </td>
                </tr>
                <tr style="border-bottom: 1px solid #e2e8f0;">
                    <td style="padding: 6px 4px; font-weight: bold; color: #7c3aed; width: 85px;">Zelle:</td>
                    <td style="padding: 6px 4px; color: #1e293b;">
                        <strong>239-603-9806</strong> <span style="color: #64748b; font-size: 11px;">(Wells Fargo · Brian Werner)</span>
                    </td>
                </tr>
                <tr style="border-bottom: 1px solid #e2e8f0;">
                    <td style="padding: 6px 4px; font-weight: bold; color: #0070ba; width: 85px;">PayPal:</td>
                    <td style="padding: 6px 4px; color: #1e293b;">
                        <strong>beingbalanced1022@gmail.com</strong>
                    </td>
                </tr>
                <tr>
                    <td style="padding: 6px 4px; font-weight: bold; color: #d97706; width: 85px;">Bitcoin:</td>
                    <td style="padding: 6px 4px; color: #1e293b;">
                        BTC address provided upon request <span style="color: #64748b; font-size: 11px;">(Contact Brian directly)</span>
                    </td>
                </tr>
            </table>
        </div>

        <!-- Somatic Tracking Companion Quick Start -->
        <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 15px; margin-top: 20px;">
            <h3 style="margin: 0 0 6px 0; font-size: 14px; color: #0f766e; text-transform: uppercase; letter-spacing: 0.5px;">Daily Somatic Tracking Companion</h3>
            <p style="margin: 0 0 10px 0; font-size: 13px; color: #334155; line-height: 1.5;">
                As part of your recovery program, you have access to your daily <strong>Somatic Symptom Tracking Companion</strong> (3 quick 30-second check-ins: Morning, Post-Exercise, and Evening).
            </p>
            <div style="text-align: left; margin: 10px 0;">
                <a href="https://balance.zero-out-method.com/som-track/" style="background-color: #0d9488; color: #ffffff; padding: 8px 16px; text-decoration: none; border-radius: 5px; font-size: 12px; font-weight: bold; display: inline-block;">Open Somatic Tracking Companion &rarr;</a>
            </div>
            <p style="margin: 0; font-size: 11px; color: #64748b; font-style: italic;">
                Tip: The companion trains your brain to observe sensations with calm curiosity rather than alarm. Keep it simple and stress-free!
            </p>
        </div>

        <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px 15px; margin-top: 20px; font-size: 0.85em; color: #475569;">
            <p style="margin: 0 0 4px 0; font-weight: bold; color: #334155;">Alternative Patient Portal Access:</p>
            <p style="margin: 0;">You can also access your patient file anytime directly at <a href="{base_url}/client/login" style="color: #0d9488; font-weight: bold;">{base_url}/client/login</a> using your email address (<code>{to_email}</code>) and your Date of Birth.</p>
        </div>
        <p style="margin-top: 25px;">Thank you,<br><strong>The Werner Institute</strong><br><span style="font-size: 0.85em; color: #888;">The Zero Øut Method™ · Brian Werner, PT, MPT</span></p>
      </body>
    </html>
    """
    msg.set_content("Please enable HTML to view this message.")
    msg.add_alternative(html_content, subtype='html')

    try:
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        else:
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            
        server.login(smtp_username, smtp_password)
        server.send_message(msg)
        server.quit()
        print(f"Assignment link sent to {to_email}")
        return True
    except Exception as e:
        print(f"Failed to send assignment link: {e}")
        return False

def send_completion_notification(client_id):
    try:
        creds = get_email_credentials()
        smtp_server = creds.get("smtp_server", "smtp.gmail.com")
        smtp_port = int(creds.get("smtp_port", 465))
        smtp_username = creds.get("smtp_username", "")
        smtp_password = creds.get("smtp_password", "")

        if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
            return False

        msg = EmailMessage()
        msg['Subject'] = f'Client Completed All Questionnaires: {client_id}'
        msg['From'] = smtp_username
        msg['To'] = "bwerner27811@gmail.com"

        try:
            from flask import request
            base_url = os.environ.get('RENDER_EXTERNAL_URL', request.host_url)
        except:
            base_url = "https://zom-portal-1.onrender.com"

        html_content = f"""
        <html>
          <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6; max-width: 600px; margin: 0 auto; padding: 20px;">
            <div style="background-color: #0d9488; padding: 20px; text-align: center; border-radius: 8px 8px 0 0;">
                <h1 style="color: #ffffff; margin: 0; font-size: 24px;">The Zero Øut Method™</h1>
                <p style="color: #ccfbf1; margin: 5px 0 0 0; font-size: 14px;">Clinical Intake Packet Completed</p>
            </div>
            <div style="background-color: #ffffff; padding: 25px; border: 1px solid #e5e7eb; border-top: none; border-radius: 0 0 8px 8px;">
                <h2 style="color: #0f766e; margin-top: 0;">Intake Packet Finalized</h2>
                <p>Client <strong>{client_id}</strong> has completed all of their assigned questionnaires and legal agreements.</p>
                <p>All scores, symptom metrics, and medical history have been automatically logged to <strong>Zero_Out_Method_Data.xlsx</strong> in your OneDrive.</p>
                <div style="margin: 25px 0; text-align: center;">
                    <a href="{base_url}" style="background-color: #0d9488; color: #ffffff; padding: 12px 25px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">Open Provider Dashboard</a>
                </div>
            </div>
          </body>
        </html>
        """
        msg.set_content(f"Client {client_id} has completed all questionnaires.")
        msg.add_alternative(html_content, subtype='html')

        with smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=10) as server:
            server.login(smtp_username, smtp_password)
            server.send_message(msg)
        print(f"Completion alert email sent successfully for {client_id}")
        return True
    except Exception as e:
        print(f"Non-fatal completion email notification error: {e}")
        return False

def send_client_documents_email(client_id, files):
    creds = get_email_credentials()
    smtp_server = creds["smtp_server"]
    smtp_port = creds["smtp_port"]
    smtp_username = creds["smtp_username"]
    smtp_password = creds["smtp_password"]

    if not smtp_password or smtp_password == "YOUR_APP_PASSWORD_HERE":
        return False

    msg = EmailMessage()
    msg['Subject'] = f'Medical Documents Uploaded: Client {client_id}'
    msg['From'] = smtp_username
    msg['To'] = smtp_username # Send it back to the provider

    html_content = f"""
    <html>
      <body style="font-family: Arial, sans-serif;">
        <h2 style="color: #0d9488;">New Medical Documents Uploaded</h2>
        <p>Client <strong>{client_id}</strong> has uploaded files to the secure portal.</p>
        <p>Please find the attached documents for your review.</p>
      </body>
    </html>
    """
    msg.set_content(f"Client {client_id} uploaded medical documents. See attachments.")
    msg.add_alternative(html_content, subtype='html')

    for file in files:
        if file.filename:
            file_data = file.read()
            # Reset file pointer if needed elsewhere
            file.seek(0)
            
            # Simple content type guessing
            maintype = 'application'
            subtype = 'octet-stream'
            if file.filename.lower().endswith('.pdf'):
                subtype = 'pdf'
            elif file.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                maintype = 'image'
                subtype = 'jpeg' if file.filename.lower().endswith(('.jpg', '.jpeg')) else 'png'
                
            msg.add_attachment(file_data, maintype=maintype, subtype=subtype, filename=file.filename)

    try:
        import smtplib
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        else:
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            
        server.login(smtp_username, smtp_password)
        server.send_message(msg)
        server.quit()
        print(f"Sent uploaded documents to {smtp_username}")
        return True
    except Exception as e:
        print(f"Failed to send uploaded documents: {e}")
        return False

@app.route('/api/assign', methods=['POST'])
def api_assign():
    if not session.get('provider_authenticated'):
        return {"success": False, "error": "Not authenticated"}, 401
        
    data = request.json
    client_id = data.get('client_id')
    client_email = data.get('client_email')
    personal_note = data.get('personal_note', '')
    forms = data.get('forms') # list of strings
    
    # Demographics are now handled client-side, set defaults for DB
    diagnosis = ""
    dob = ""
    age = ""
    gender = ""
    
    if not all([client_id, forms]):
        return {"success": False, "error": "Missing required fields"}, 400
        
    token = secrets.token_hex(4)
    
    base_url = get_production_base_url(data.get('base_url'))
    short_link = f"{base_url}/start/{token}"
    forms_str = ",".join(forms)
    date_created = datetime.now().isoformat()
    
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO assignments VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                  (token, client_id, client_email, diagnosis, dob, age, gender, forms_str, date_created))
        conn.commit()
        conn.close()
    except Exception as e:
        return {"success": False, "error": f"Database error: {str(e)}"}, 500
        
    email_sent = False
    if client_email:
        email_sent = send_assignment_email(client_email, short_link, personal_note, base_url=base_url)
        
    return {"success": True, "token": token, "link": short_link, "email_sent": email_sent}

@app.route('/start/<token>')
def start_assignment(token):
    try:
        from urllib.parse import urlencode
        init_assignments_db()
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        c.execute("SELECT * FROM assignments WHERE token=?", (token,))
        row = c.fetchone()
        conn.close()
        
        # Resilient Fallback: If token not found in SQLite (e.g. after deployment restart), 
        # launch direct clinical intake battery so client NEVER gets blocked or bounced to login!
        if not row:
            session['client_token'] = token
            params = {
                'client_id': session.get('logged_in_client_id', ''),
                'remaining_forms': 'mdds_severity,ssq,dhi,vss,hads'
            }
            return redirect(f"/form/demographics?{urlencode(params)}")
            
        client_id = row['client_id']
        remaining_forms = (row['forms'] if 'forms' in row.keys() else (row['remaining_forms'] if 'remaining_forms' in row.keys() else '')) or '' # Entire list of forms to be processed AFTER demographics
        
        # If the queue has been completed or cleared, authenticate and redirect to client dashboard
        if not remaining_forms:
            session['client_authenticated'] = True
            session['logged_in_client_id'] = str(client_id)
            return redirect(url_for('client_dashboard', client_id=client_id))
            
        # Save token to session for auto-saving progress
        session['client_token'] = token
        session['client_authenticated'] = True
        session['logged_in_client_id'] = str(client_id)
        
        from urllib.parse import urlencode
        
        # Check for Fast-Track (bypass demographics)
        forms_list = [f.strip() for f in remaining_forms.split(',') if f.strip()]
        if forms_list and forms_list[0] == 'bypass_demo':
            forms_list.pop(0) # Remove flag
            remaining_forms = ','.join(forms_list)
            
            # If nothing left after removing bypass_demo, direct to dashboard to review completed battery
            if not remaining_forms:
                return redirect(url_for('client_dashboard', client_id=client_id))
                
            params = {
                'client_id': client_id,
                'remaining_forms': remaining_forms
            }
            first_form = forms_list[0] if forms_list else 'demographics'
            return redirect(f"/form/{first_form}?{urlencode(params)}")
            
        # If 'demographics' is explicitly in the form list, strip it so it doesn't loop back to demographics
        if forms_list and forms_list[0] == 'demographics':
            forms_list.pop(0)
            remaining_forms = ','.join(forms_list)
            
        params = {
            'client_id': client_id,
            'remaining_forms': remaining_forms
        }
        
        return redirect(f"/form/demographics?{urlencode(params)}")
        
    except Exception as e:
        return f"Error loading assignment: {str(e)}", 500

@app.route('/public/intake')
def public_intake():
    import random
    import string
    from urllib.parse import urlencode
    
    random_id = ''.join(random.choices(string.digits, k=5))
    client_id = f"LEAD-{random_id}"
    
    remaining_forms = "intake,hads,ssq"
    
    params = {
        'client_id': client_id,
        'remaining_forms': remaining_forms,
        'diagnosis': 'Pending Evaluation'
    }
    
    return redirect(f"/form/demographics?{urlencode(params)}")

@app.route('/form/demographics', methods=['GET', 'POST'])
def form_demographics():
    if request.method == 'POST':
        client_id = request.form.get('client_id')
        dob = request.form.get('dob')
        age = request.form.get('age')
        if not age and dob:
            try:
                dob_dt = datetime.strptime(str(dob).strip(), '%Y-%m-%d')
                age = str((datetime.now() - dob_dt).days // 365)
            except:
                age = ''
        gender = request.form.get('gender')
        diagnosis = request.form.get('diagnosis')
        
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        client_name = f"{first_name} {last_name}".strip()
        
        client_email = request.form.get('client_email', '')
        client_phone = request.form.get('client_phone', '')
        
        onset = request.form.get('onset', '')
        trigger = request.form.get('trigger', '')
        pre_existing = request.form.get('pre_existing', '')
        story = request.form.get('story', '')
        
        details = ""
        if diagnosis == "MDDS":
            details = f"Onset: {onset}" + (f", Trigger: {trigger}" if onset == "Triggered" else "")
        elif diagnosis == "PPPD":
            details = f"Pre-existing: {pre_existing}"
            
        extra_responses = {
            "Client Name": client_name,
            "Email": client_email,
            "Phone": client_phone,
            "Diagnosis Details": details,
            "Story": story
        }
        
        save_submission(client_id, diagnosis, dob, age, gender, "Patient Demographics & Onset", 0, extra_responses)
        
        # Check for uploaded medical documents (handled asynchronously to prevent freezing)
        uploaded_files = request.files.getlist('medical_documents')
        valid_files = [f for f in uploaded_files if f.filename]
        if valid_files:
            import tempfile
            import threading
            temp_dir = tempfile.gettempdir()
            saved_file_paths = []
            for file in valid_files:
                filename = secure_filename(file.filename)
                local_path = os.path.join(temp_dir, f"{client_id}_{filename}")
                file.save(local_path)
                saved_file_paths.append((local_path, filename))
                
            def async_upload_and_notify(file_tuples, c_id, l_name, f_name, c_dob):
                try:
                    for lp, fn in file_tuples:
                        try:
                            upload_client_document_to_onedrive(lp, fn, l_name, f_name, c_dob)
                        except Exception as e:
                            print(f"Async OneDrive upload warning: {e}")
                    # Email alert with attachment
                    try:
                        creds = get_email_credentials()
                        smtp_user = creds.get("smtp_username", "")
                        smtp_pass = creds.get("smtp_password", "")
                        if smtp_pass and smtp_pass != "YOUR_APP_PASSWORD_HERE":
                            msg = EmailMessage()
                            msg['Subject'] = f'Medical Documents Uploaded: Client {c_id}'
                            msg['From'] = smtp_user
                            msg['To'] = smtp_user
                            msg.set_content(f"Client {c_id} ({f_name} {l_name}) uploaded {len(file_tuples)} medical documents.")
                            for lp, fn in file_tuples:
                                if os.path.exists(lp):
                                    with open(lp, 'rb') as f_read:
                                        msg.add_attachment(f_read.read(), maintype='application', subtype='octet-stream', filename=fn)
                            with smtplib.SMTP_SSL(creds.get("smtp_server", "smtp.gmail.com"), int(creds.get("smtp_port", 465)), timeout=8) as s:
                                s.login(smtp_user, smtp_pass)
                                s.send_message(msg)
                    except Exception as ex_mail:
                        print(f"Async mail notice warning: {ex_mail}")
                except Exception as ex_all:
                    print(f"Background upload task error: {ex_all}")

            threading.Thread(target=async_upload_and_notify, args=(saved_file_paths, client_id, last_name, first_name, dob), daemon=True).start()
            
        return handle_next_form(request.form)
        
    return render_template('client_demographics.html', **get_template_args(request))

@app.route('/form/intake', methods=['GET', 'POST'])
def form_intake():
    if request.method == 'POST':
        q1 = int(request.form.get('q1', '0'))
        q2 = int(request.form.get('q2', '0'))
        q3 = int(request.form.get('q3', '0'))
        q4 = int(request.form.get('q4', '0'))
        q5 = int(request.form.get('q5', '0'))
        q6 = int(request.form.get('q6', '0'))
        q7 = int(request.form.get('q7', '0'))
        q8 = int(request.form.get('q8', '0'))
        
        sec1_score = q1 + q2 + q3
        sec2_score = q4 + q5 + q6
        sec3_score = q7 + q8
        total_score = sec1_score + sec2_score + sec3_score
        
        responses = {
            "onset": request.form.get('onset', ''),
            "duration": request.form.get('duration', ''),
            "meds_general": request.form.get('meds_general', ''),
            "meds_disorder": request.form.get('meds_disorder', ''),
            "supplements": request.form.get('supplements', ''),
            "sec1_score": sec1_score,
            "sec2_score": sec2_score,
            "sec3_score": sec3_score,
            "raw_answers": [q1, q2, q3, q4, q5, q6, q7, q8]
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'Intake Questionnaire', total_score, responses
        )
        return handle_next_form(request.form)
        
    return render_template('intake.html', **get_template_args(request))

@app.route('/form/dhi', methods=['GET', 'POST'])
def form_dhi():
    if request.method == 'POST':
        total_score = 0
        responses = []
        for i in range(1, 26):
            ans = request.form.get(f'q{i}', '0')
            score = int(ans)
            total_score += score
            responses.append(score)
            
        # Standard Jacobson & Newman Subscales
        p_indices = [1, 4, 11, 12, 13, 17, 25] # Physical (7 items, max 28)
        f_indices = [3, 5, 6, 7, 8, 14, 16, 19, 24] # Functional (9 items, max 36)
        e_indices = [2, 9, 10, 15, 18, 20, 21, 22, 23] # Emotional / Behavioral (9 items, max 36)
        
        p_score = sum(responses[idx-1] for idx in p_indices)
        f_score = sum(responses[idx-1] for idx in f_indices)
        e_score = sum(responses[idx-1] for idx in e_indices)
        
        extra_responses = {
            "physical_score": p_score,
            "functional_score": f_score,
            "emotional_score": e_score,
            "raw_answers": responses
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'DHI', total_score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('dhi.html', **get_template_args(request))

@app.route('/form/vvas', methods=['GET', 'POST'])
def form_vvas():
    if request.method == 'POST':
        total_score = 0
        responses = []
        for i in range(1, 10):
            ans = request.form.get(f'q{i}', '0')
            score = int(ans)
            total_score += score
            responses.append(score)
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'VVAS', total_score, responses
        )
        return handle_next_form(request.form)
        
    return render_template('vvas.html', **get_template_args(request))

@app.route('/form/vaai9', methods=['GET', 'POST'])
def form_vaai9():
    if request.method == 'POST':
        total_score = 0
        responses = []
        for i in range(1, 10):
            ans = request.form.get(f'q{i}', '0')
            score = int(ans)
            total_score += score
            responses.append(score)
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'VAAI-9', total_score, responses
        )
        return handle_next_form(request.form)
        
    return render_template('vaai9.html', **get_template_args(request))

@app.route('/form/npq', methods=['GET', 'POST'])
def form_npq():
    if request.method == 'POST':
        total_score = 0
        responses = []
        for i in range(1, 13):
            ans = request.form.get(f'q{i}', '0')
            score = int(ans)
            total_score += score
            responses.append(score)
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'NPQ', total_score, responses
        )
        return handle_next_form(request.form)
        
    return render_template('npq.html', **get_template_args(request))

@app.route('/form/severity', methods=['GET', 'POST'])
def form_severity():
    if request.method == 'POST':
        total_score = 0
        responses = []
        for i in range(1, 15):
            ans = request.form.get(f'q{i}', '0')
            score = int(ans)
            total_score += score
            responses.append(score)
            
        extra_responses = {
            "onset_date": request.form.get('onset_date', ''),
            "assessment_type": request.form.get('assessment_type', ''),
            "raw_answers": responses
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'Vertigo Symptom Scale (VSS)', total_score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('severity.html', **get_template_args(request))

@app.route('/form/vss', methods=['GET', 'POST'])
def form_vss():
    return form_severity()

@app.route('/form/mdds_severity', methods=['GET', 'POST'])
def form_mdds_severity():
    if request.method == 'POST':
        score = int(request.form.get('severity_score', '0'))
        notes = request.form.get('notes', '')
        symptoms = request.form.getlist('symptoms')
        
        extra_responses = {
            "score": score,
            "symptoms": symptoms,
            "symptom_count": len(symptoms),
            "notes": notes
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'MdDS Foundation Severity Scale', score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('mdds_severity.html', **get_template_args(request))

@app.route('/form/phq_gad', methods=['GET', 'POST'])
def form_phq_gad():
    if request.method == 'POST':
        phq_score = 0
        gad_score = 0
        phq_responses = []
        gad_responses = []
        
        for i in range(1, 10):
            ans = int(request.form.get(f'phq_{i}', '0'))
            phq_score += ans
            phq_responses.append(ans)
            
        for i in range(1, 8):
            ans = int(request.form.get(f'gad_{i}', '0'))
            gad_score += ans
            gad_responses.append(ans)
            
        difficulty = int(request.form.get('difficulty', '0'))
        
        extra_responses = {
            "phq_score": phq_score,
            "gad_score": gad_score,
            "difficulty_score": difficulty,
            "phq_raw": phq_responses,
            "gad_raw": gad_responses
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'PHQ-9 and GAD-7', phq_score + gad_score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('phq_gad.html', **get_template_args(request))

@app.route('/form/ssq', methods=['GET', 'POST'])
def form_ssq():
    if request.method == 'POST':
        # SSQ Kennedy (1993) scoring
        # Nausea items: 1, 6, 7, 8, 9, 15, 16
        # Oculomotor items: 1, 2, 3, 4, 5, 9, 11
        # Disorientation items: 5, 8, 10, 11, 12, 13, 14
        
        q = {}
        for i in range(1, 17):
            q[i] = int(request.form.get(f'q{i}', '0'))
            
        n_raw = q[1] + q[6] + q[7] + q[8] + q[9] + q[15] + q[16]
        o_raw = q[1] + q[2] + q[3] + q[4] + q[5] + q[9] + q[11]
        d_raw = q[5] + q[8] + q[10] + q[11] + q[12] + q[13] + q[14]
        
        n_score = round(n_raw * 9.54, 2)
        o_score = round(o_raw * 7.58, 2)
        d_score = round(d_raw * 13.92, 2)
        total_severity = round((n_raw + o_raw + d_raw) * 3.74, 2)
        
        extra_responses = {
            "Nausea_Score": n_score,
            "Oculomotor_Score": o_score,
            "Disorientation_Score": d_score,
            "Total_Severity": total_severity,
            "raw_answers": [q[i] for i in range(1, 17)]
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'SSQ', total_severity, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('ssq.html', **get_template_args(request))

@app.route('/form/hads', methods=['GET', 'POST'])
def form_hads():
    if request.method == 'POST':
        q = {}
        for i in range(1, 15):
            q[i] = int(request.form.get(f'q{i}', '0'))
            
        anxiety_score = q[1] + q[3] + q[5] + q[7] + q[9] + q[11] + q[13]
        depression_score = q[2] + q[4] + q[6] + q[8] + q[10] + q[12] + q[14]
        total_score = anxiety_score + depression_score
        
        extra_responses = {
            "HADS_Anxiety": anxiety_score,
            "HADS_Depression": depression_score,
            "raw_answers": [q[i] for i in range(1, 15)]
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'HADS', total_score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('hads.html', **get_template_args(request))


@app.route('/form/psfs', methods=['GET', 'POST'])
def form_psfs():
    if request.method == 'POST':
        extra_responses = {}
        total_score = 0
        num_activities = 0
        
        for i in range(1, 6):
            activity = request.form.get(f'activity_{i}', '').strip()
            score_str = request.form.get(f'score_{i}', '')
            if activity and score_str:
                score = int(score_str)
                total_score += score
                num_activities += 1
                extra_responses[f'activity_{i}'] = activity
                extra_responses[f'score_{i}'] = score
                
        # We can store the average impairment rating or the sum.
        # Let's just store the sum in the total_score and the individual in extra_responses.
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'PSFS 2.0', total_score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('psfs.html', **get_template_args(request))

@app.route('/form/abc', methods=['GET', 'POST'])
def form_abc():
    if request.method == 'POST':
        total_score = 0
        responses = []
        for i in range(1, 17):
            ans = int(request.form.get(f'q_{i}', '50'))
            total_score += ans
            responses.append(ans)
            
        abc_score = total_score / 16.0
        extra_responses = {
            "abc_score_percentage": abc_score,
            "raw_responses": responses
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'ABC Scale', abc_score, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('abc_scale.html', **get_template_args(request))

@app.route('/form/tsk_d', methods=['GET', 'POST'])
def form_tsk_d():
    if request.method == 'POST':
        client_id = request.form.get('client_id')
        dob = request.form.get('dob')
        age = request.form.get('age')
        gender = request.form.get('gender')
        diagnosis = request.form.get('diagnosis')
        
        reverse_scored_items = [4, 8, 12, 16]
        
        total_score = 0
        responses_dict = {}
        
        for i in range(1, 18):
            q_val = request.form.get(f'q{i}', '0')
            if q_val:
                val = int(q_val)
                # Apply reverse scoring for specific items
                if i in reverse_scored_items:
                    val = 5 - val
                total_score += val
                responses_dict[f'Q{i}'] = val
        
        save_submission(client_id, diagnosis, dob, age, gender, "Tampa Scale for Kinesiophobia - Dizziness (TSK-D)", total_score, responses_dict)
        return handle_next_form(request.form)
        
    return render_template('tsk_d.html', **get_template_args(request))

@app.route('/form/consent_medicare', methods=['GET', 'POST'])
def form_consent_medicare():
    if request.method == 'POST':
        signature = request.form.get('signature', '').strip()
        date_signed = request.form.get('date_signed', '')
        email_receipts = request.form.get('email_receipts', '')
        
        ec_first = request.form.get('ec_first', '')
        ec_last = request.form.get('ec_last', '')
        ec_phone = request.form.get('ec_phone', '')
        ec_email = request.form.get('ec_email', '')
        
        extra_responses = {
            "signature": signature,
            "date_signed": date_signed,
            "emergency_contact": f"{ec_first} {ec_last} | {ec_phone} | {ec_email}",
            "consent_type": "Medicare Wellness Agreement",
            "research_consent_granted": True,
            "hold_harmless_granted": True,
            "email_receipts": email_receipts
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'Medicare Consent', 0, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('consent_medicare.html', **get_template_args(request))

@app.route('/form/consent_private', methods=['GET', 'POST'])
def form_consent_private():
    if request.method == 'POST':
        signature = request.form.get('signature', '').strip()
        date_signed = request.form.get('date_signed', '')
        email_receipts = request.form.get('email_receipts', '')
        
        ec_first = request.form.get('ec_first', '')
        ec_last = request.form.get('ec_last', '')
        ec_phone = request.form.get('ec_phone', '')
        ec_email = request.form.get('ec_email', '')
        
        extra_responses = {
            "signature": signature,
            "date_signed": date_signed,
            "email_receipts": email_receipts,
            "emergency_contact": f"{ec_first} {ec_last} | {ec_phone} | {ec_email}",
            "consent_type": "Private Pay Wellness Agreement",
            "research_consent_granted": True,
            "hold_harmless_granted": True
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'Private Pay Consent', 0, extra_responses
        )
        return handle_next_form(request.form)
        
    return render_template('consent_private.html', **get_template_args(request))
@app.route('/form/hold_harmless', methods=['GET', 'POST'])
def form_hold_harmless():
    if request.method == 'POST':
        signature = request.form.get('signature', '').strip()
        date_signed = request.form.get('date_signed', '')
        rep_name = request.form.get('rep_name', '')
        rep_relationship = request.form.get('rep_relationship', '')
        email_receipts = request.form.get('email_receipts', '')
        
        extra_responses = {
            "signature": signature,
            "date_signed": date_signed,
            "rep_name": rep_name,
            "rep_relationship": rep_relationship,
            "consent_type": "Standalone Hold Harmless Agreement",
            "hold_harmless_granted": True,
            "email_receipts": email_receipts
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'Hold Harmless', 0, extra_responses
        )
        return handle_next_form(request.form)

    return render_template('hold_harmless.html', **get_template_args(request))

@app.route('/form/stimulus_log', methods=['GET', 'POST'])
def form_stimulus_log():
    if request.method == 'POST':
        time_of_day = request.form.get('time_of_day', 'morning')
        try:
            score = int(float(request.form.get('score', '0')))
        except ValueError:
            score = 0
        color = request.form.get('color', 'green')
        notes = request.form.get('notes', '')
        
        extra_responses = {
            "time_of_day": time_of_day,
            "score": score,
            "color": color,
            "notes": notes
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'Universal Stimulus Log', score, extra_responses
        )
        # Often the stimulus log is standalone or end of the chain, but we handle next form anyway
        return handle_next_form(request.form)
        
    # We fetch historical data to display the 3D chart
    try:
        download_excel_from_onedrive(DATA_FILE)
    except:
        pass
    df = pd.read_excel(DATA_FILE) if os.path.exists(DATA_FILE) else pd.DataFrame()
    history = []
    client_id_target = request.args.get('client_id', '')
    if not df.empty and client_id_target:
        # Get only the Stimulus Logs for this client
        mask = (df['Client_ID'] == client_id_target) & (df['Questionnaire'] == 'Universal Stimulus Log')
        client_logs = df[mask]
        for _, row in client_logs.iterrows():
            import ast
            try:
                resp_dict = ast.literal_eval(row['Responses'])
                history.append({
                    'date': row['Date'],
                    'time_of_day': resp_dict.get('time_of_day', ''),
                    'score': resp_dict.get('score', 0),
                    'color': resp_dict.get('color', 'green')
                })
            except:
                pass
                
    return render_template('stimulus.html', history=history, **get_template_args(request))

@app.route('/form/mdds_daily_log', methods=['GET', 'POST'])
def form_mdds_daily_log():
    if request.method == 'POST':
        # The frontend submits all data as a JSON string in a hidden field
        all_data_str = request.form.get('all_data', '{}')
        try:
            all_data = json.loads(all_data_str)
            score = int(float(all_data.get('overall_score', 0)))
        except Exception:
            all_data = {}
            score = 0
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            request.form.get('dob'), request.form.get('age'), request.form.get('gender'),
            'MdDS Daily Log', score, all_data
        )
        return handle_next_form(request.form)
        
    return render_template('mdds_daily_log.html', **get_template_args(request))

@app.route('/form/ctsib', methods=['GET', 'POST'])
def form_ctsib():
    # Security: Require patient (or provider) login to access this proprietary test
    if not session.get('client_id') and not session.get('provider_id'):
        return redirect(url_for('client_login'))

    if request.method == 'POST':
        # The frontend submits all data as a JSON payload via fetch
        data = request.json or {}
        results = data.get('results', {})
        client = data.get('client', {})
        score = results.get('comp', 0)
        
        save_submission(
            client.get('code'),
            client.get('dx'),
            client.get('dob'),
            client.get('age', ''),
            client.get('gender'),
            'CTSIB Balance Test',
            score,
            data
        )
        return {"status": "success"}
        
    return render_template('ctsib.html', **get_template_args(request))

@app.route('/provider/sensory_strategy', methods=['GET', 'POST'])
def provider_sensory_strategy():
    if request.method == 'POST':
        # Provider submitted form, does not flow into client packet logic
        factors = request.form.getlist('factors')
        other_notes = request.form.get('other_notes', '')
        
        extra_responses = {
            "selected_factors": factors,
            "other_notes": other_notes
        }
            
        save_submission(
            request.form.get('client_id'), request.form.get('diagnosis'),
            'N/A', 'N/A', 'N/A', # Provider forms don't capture DOB/Age/Gender directly here unless we fetch from db
            'Sensory Strategy Checklist', len(factors), extra_responses
        )
        return redirect(url_for('index'))
        
    return render_template('sensory_strategy.html')

@app.route('/client/login', methods=['GET', 'POST'])
def client_login():
    if request.method == 'POST':
        login_identifier = request.form.get('client_id', '').strip()
        dob = request.form.get('dob', '').strip()
        
        try:
            download_excel_from_onedrive(DATA_FILE)
        except:
            pass
            
        matched_client_id = None
        
        # 1. First check assignments.db for matching client_email or client_id with DOB
        try:
            conn = get_db_connection()
            if '@' in login_identifier:
                row = conn.execute("SELECT client_id, dob FROM assignments WHERE LOWER(client_email) = LOWER(?) ORDER BY date_created DESC LIMIT 1", (login_identifier,)).fetchone()
            else:
                row = conn.execute("SELECT client_id, dob FROM assignments WHERE LOWER(client_id) = LOWER(?) ORDER BY date_created DESC LIMIT 1", (login_identifier,)).fetchone()
            
            if row:
                rec_dob = str(row['dob'] or '').strip()
                if not rec_dob or rec_dob == dob or rec_dob.replace('-', '') == dob.replace('-', ''):
                    matched_client_id = row['client_id']
            conn.close()
        except Exception as e:
            print(f"Error checking assignments.db for client login: {e}")

        # 2. Check Zero_Out_Method_Data.xlsx if not yet matched
        if not matched_client_id and os.path.exists(DATA_FILE):
            try:
                df = pd.read_excel(DATA_FILE).fillna('')
                if 'Client_ID' in df.columns:
                    mask_id = (df['Client_ID'].astype(str).str.strip().str.lower() == str(login_identifier).lower())
                    if 'DOB' in df.columns and dob:
                        df_dob_str = df['DOB'].astype(str).str.strip()
                        mask_dob = (df_dob_str == str(dob)) | (df_dob_str.str.replace('-', '') == str(dob).replace('-', ''))
                        matched_rows = df[mask_id & mask_dob]
                        if not matched_rows.empty:
                            matched_client_id = str(matched_rows.iloc[0]['Client_ID'])
                    elif not dob and not df[mask_id].empty:
                        matched_client_id = str(df[mask_id].iloc[0]['Client_ID'])
            except Exception as e:
                print(f"Error checking Excel for client login: {e}")

        if matched_client_id:
            session['client_authenticated'] = True
            session['logged_in_client_id'] = matched_client_id
            return redirect(url_for('client_dashboard'))
                    
        return render_template('client_login.html', error="Invalid Email / Client ID or Date of Birth. Please try again.")
        
    return render_template('client_login.html')

@app.route('/client/quick_log')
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


@app.route('/client/upload_document', methods=['POST'])
def client_upload_document():
    if not session.get('client_authenticated') and not session.get('provider_authenticated'):
        return jsonify({"success": False, "error": "Not authenticated"}), 401

    client_id = request.form.get('client_id') or session.get('logged_in_client_id')
    if not client_id:
        return jsonify({"success": False, "error": "Missing client ID"}), 400

    files = request.files.getlist('documents')
    if not files or all(f.filename == '' for f in files):
        return jsonify({"success": False, "error": "No files selected"}), 400

    allowed_exts = {'.pdf', '.jpg', '.jpeg', '.png', '.doc', '.docx', '.txt', '.csv'}
    uploaded_records = []
    
    upload_dir = os.path.join(BASE_DIR, 'client_uploads')
    os.makedirs(upload_dir, exist_ok=True)
    
    conn = get_db_connection()
    c = conn.cursor()

    for file in files:
        if not file or not file.filename:
            continue
        ext = os.path.splitext(file.filename)[1].lower()
        if ext not in allowed_exts:
            continue

        orig_name = file.filename
        safe_name = f"{client_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{secure_filename(orig_name)}"
        local_path = os.path.join(upload_dir, safe_name)
        
        file.save(local_path)
        file_size_bytes = os.path.getsize(local_path)
        if file_size_bytes < 1024 * 1024:
            file_size_str = f"{file_size_bytes / 1024:.1f} KB"
        else:
            file_size_str = f"{file_size_bytes / (1024 * 1024):.1f} MB"

        # Stream directly to OneDrive via Microsoft Graph API
        onedrive_status = "In File / Synced to OneDrive"
        try:
            upload_client_document_to_onedrive(local_path, safe_name, str(client_id), "Medical_Records", "")
        except Exception as e:
            print(f"Non-fatal OneDrive document sync warning: {e}")
            onedrive_status = "Received in Portal"

        upload_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        # Deduplication check: if file with same original name already exists for this client, update it rather than duplicating
        c.execute('SELECT id FROM uploaded_documents WHERE client_id = ? AND original_filename = ?', (str(client_id), orig_name))
        existing_doc = c.fetchone()
        if existing_doc:
            c.execute('''UPDATE uploaded_documents 
                         SET filename=?, file_type=?, file_size=?, upload_date=?, status=? 
                         WHERE id=?''',
                      (safe_name, ext.replace('.', '').upper(), file_size_str, upload_date, onedrive_status, existing_doc['id']))
        else:
            c.execute('''INSERT INTO uploaded_documents (client_id, filename, original_filename, file_type, file_size, upload_date, status)
                         VALUES (?, ?, ?, ?, ?, ?, ?)''',
                      (str(client_id), safe_name, orig_name, ext.replace('.', '').upper(), file_size_str, upload_date, onedrive_status))
        conn.commit()

        uploaded_records.append({
            "original_filename": orig_name,
            "file_type": ext.replace('.', '').upper(),
            "file_size": file_size_str,
            "upload_date": upload_date,
            "status": onedrive_status
        })

    conn.close()

    # Send notification email to provider
    try:
        creds = get_email_credentials()
        smtp_user = creds.get("smtp_username", "")
        smtp_pass = creds.get("smtp_password", "")
        if smtp_pass and smtp_pass != "YOUR_APP_PASSWORD_HERE":
            msg = EmailMessage()
            msg['Subject'] = f'New Medical Documents Uploaded: Client {client_id}'
            msg['From'] = smtp_user
            msg['To'] = "bwerner27811@gmail.com"
            file_list_html = "".join([f"<li><strong>{r['original_filename']}</strong> ({r['file_size']}, {r['file_type']})</li>" for r in uploaded_records])
            msg.set_content(f"Client {client_id} uploaded {len(uploaded_records)} new documents.")
            msg.add_alternative(f"""
            <html>
              <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
                <h3 style="color: #0d9488;">New Client Document Upload</h3>
                <p>Client <strong>{client_id}</strong> has just uploaded new medical records to their portal:</p>
                <ul>{file_list_html}</ul>
                <p>Files have been securely synced to your <strong>OneDrive</strong> client folder.</p>
              </body>
            </html>
            """, subtype='html')
            with smtplib.SMTP_SSL(creds.get("smtp_server", "smtp.gmail.com"), int(creds.get("smtp_port", 465)), timeout=10) as s:
                s.login(smtp_user, smtp_pass)
                s.send_message(msg)
    except Exception as e:
        print(f"Non-fatal provider document upload alert error: {e}")

    return jsonify({"success": True, "uploaded": uploaded_records})

@app.route('/client/document/<int:doc_id>')
def download_client_document(doc_id):
    if not session.get('client_authenticated') and not session.get('provider_authenticated'):
        return redirect(url_for('client_login'))

    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM uploaded_documents WHERE id = ?', (doc_id,))
    doc = c.fetchone()
    conn.close()

    if not doc:
        return "Document not found.", 404

    # Security check: if client, ensure document belongs to them
    if session.get('client_authenticated') and str(session.get('logged_in_client_id')) != str(doc['client_id']):
        return "Unauthorized", 403

    local_path = os.path.join(BASE_DIR, 'client_uploads', doc['filename'])
    if os.path.exists(local_path):
        return send_file(local_path, as_attachment=True, download_name=doc['original_filename'])
    
    return "File stored in cloud OneDrive.", 200

@app.route('/client/dashboard')
def client_dashboard():
    # Allow either authenticated clients or authenticated providers
    if not session.get('client_authenticated') and not session.get('provider_authenticated'):
        return redirect(url_for('client_login'))
        
    # If provider is viewing, they can pass client_id in URL args. Otherwise use session.
    if session.get('provider_authenticated') and request.args.get('client_id'):
        client_id = request.args.get('client_id')
    else:
        client_id = session.get('logged_in_client_id')
    
    try:
        download_excel_from_onedrive(DATA_FILE)
    except:
        pass
        
    if not os.path.exists(DATA_FILE):
        return "Database not found."
        
    df = pd.read_excel(DATA_FILE).fillna('')
    mask = df['Client_ID'].astype(str) == str(client_id) if 'Client_ID' in df.columns else pd.Series([False]*len(df))
    client_data = df[mask].to_dict('records') if not df.empty and 'Client_ID' in df.columns else []
    
    protocol_settings = None
    uploaded_docs = []
    pending_assignment = None
    
    try:
        init_assignments_db()
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('SELECT settings_json FROM protocols WHERE client_id = ?', (client_id,))
        protocol_row = c.fetchone()
        if protocol_row and protocol_row['settings_json']:
            try:
                protocol_settings = json.loads(protocol_row['settings_json'])
            except:
                pass

        latest_telemetry = None
        c.execute('SELECT * FROM client_generator_telemetry WHERE client_id = ? ORDER BY id DESC LIMIT 1', (str(client_id),))
        telem_row = c.fetchone()
        if telem_row:
            latest_telemetry = dict(telem_row)

        c.execute('SELECT * FROM uploaded_documents WHERE client_id = ? ORDER BY original_filename ASC', (str(client_id),))
        uploaded_docs = [dict(row) for row in c.fetchall()]

        # Extract all completed questionnaire names for this client
        completed_q_names = set([str(r.get('Questionnaire', '')).strip().upper() for r in client_data if r.get('Questionnaire')])
        has_demographics = any(r.get('DOB') or r.get('Age') for r in client_data)
        
        # Query assignments for assigned battery
        c.execute('''SELECT token, forms, diagnosis, date_created 
                     FROM assignments 
                     WHERE LOWER(client_id) = LOWER(?) OR LOWER(client_email) = LOWER(?) 
                     ORDER BY date_created DESC LIMIT 1''', (str(client_id), str(client_id)))
        assign_row = c.fetchone()
        
        assigned_battery_raw = []
        if assign_row:
            raw_str = assign_row['forms'] or ''
            assigned_battery_raw = [f.strip() for f in raw_str.split(',') if f.strip() and f.strip() != 'bypass_demo']
        
        if not assigned_battery_raw:
            # Default standard MdDS / Vestibular intake battery if none explicitly stored
            assigned_battery_raw = ['demographics', 'mdds_severity', 'ssq', 'dhi', 'vss', 'hads']

        form_meta = {
            'demographics': {'name': 'Client Demographics & History', 'match': ['DEMOGRAPHICS', 'INTAKE', 'PATIENT DEMOGRAPHICS'], 'route': 'demographics'},
            'intake': {'name': 'Clinical Intake & Health History', 'match': ['INTAKE', 'DEMOGRAPHICS', 'CLINICAL INTAKE'], 'route': 'demographics'},
            'hold_harmless': {'name': 'Hold Harmless Agreement', 'match': ['HOLD HARMLESS', 'LIABILITY'], 'route': 'hold_harmless'},
            'consent_private': {'name': 'Informed Consent Agreement', 'match': ['CONSENT', 'PRIVATE PAY'], 'route': 'consent_private'},
            'consent_medicare': {'name': 'Medicare Wellness Consent', 'match': ['MEDICARE'], 'route': 'consent_medicare'},
            'mdds': {'name': 'MdDS Severity Scale (0–10)', 'match': ['MDDS', 'MDDS_SCALE', 'MDDS SEVERITY', 'MDDS FOUNDATION'], 'route': 'mdds'},
            'mdds_severity': {'name': 'MdDS Severity Scale (0–10)', 'match': ['MDDS', 'MDDS_SCALE', 'MDDS SEVERITY', 'MDDS FOUNDATION'], 'route': 'mdds_severity'},
            'ssq': {'name': 'Simulator Sickness Questionnaire (SSQ)', 'match': ['SSQ', 'SIMULATOR SICKNESS'], 'route': 'ssq'},
            'dhi': {'name': 'Dizziness Handicap Inventory (DHI)', 'match': ['DHI', 'DIZZINESS HANDICAP'], 'route': 'dhi'},
            'vss': {'name': 'Vertigo Symptom Scale (VSS)', 'match': ['VSS', 'VERTIGO SYMPTOM SCALE', 'SYMPTOM SEVERITY SCALE', 'SEVERITY SCALE', 'SEVERITY'], 'route': 'vss'},
            'hads': {'name': 'Hospital Anxiety & Depression (HADS)', 'match': ['HADS', 'HOSPITAL ANXIETY'], 'route': 'hads'},
            'npq': {'name': 'Niigata PPPD Questionnaire (NPQ)', 'match': ['NPQ', 'NIIGATA'], 'route': 'npq'},
            'vvas': {'name': 'Visual Vertigo Analog Scale (VVAS)', 'match': ['VVAS', 'VISUAL VERTIGO'], 'route': 'vvas'},
            'vaai9': {'name': 'Vestibular Avoidance (VAAI-9)', 'match': ['VAAI-9', 'VAAI9', 'VAAI'], 'route': 'vaai9'},
            'abc': {'name': 'Balance Confidence Scale (ABC)', 'match': ['ABC', 'ACTIVITIES-SPECIFIC BALANCE'], 'route': 'abc'},
            'psfs': {'name': 'Patient-Specific Functional Scale', 'match': ['PSFS'], 'route': 'psfs'},
            'tsk_d': {'name': 'Kinesiophobia Scale (TSK-D)', 'match': ['TSK-D', 'TSKD', 'TSK', 'TAMPA', 'KINESIOPHOBIA'], 'route': 'tsk_d'}
        }

        battery_checklist = []
        next_form_to_resume = None
        remaining_queue = []

        for f_key in assigned_battery_raw:
            meta = form_meta.get(f_key, {'name': f_key.replace('_', ' ').title(), 'match': [f_key.upper()], 'route': f_key})
            
            # Check if completed
            is_done = False
            score_display = None
            
            if f_key in ['demographics', 'intake'] and has_demographics:
                is_done = True
            else:
                for match_term in meta['match']:
                    for comp in completed_q_names:
                        if match_term in comp:
                            is_done = True
                            # Find score from client_data
                            for c_rec in client_data:
                                if match_term in str(c_rec.get('Questionnaire', '')).upper():
                                    sc = c_rec.get('Total_Score')
                                    if sc != '' and sc is not None:
                                        score_display = str(sc)
                            break
                    if is_done:
                        break

            if not is_done:
                remaining_queue.append(f_key)
                if next_form_to_resume is None:
                    next_form_to_resume = {
                        'key': f_key,
                        'name': meta['name'],
                        'route': meta['route']
                    }

            battery_checklist.append({
                'key': f_key,
                'name': meta['name'],
                'route': meta['route'],
                'is_completed': is_done,
                'score': score_display,
                'url': f"/form/{meta['route']}?client_id={client_id}&remaining_forms=dashboard_return"
            })

        completed_count = sum(1 for item in battery_checklist if item['is_completed'])
        total_count = len(battery_checklist)
        pct_complete = int((completed_count / total_count * 100)) if total_count > 0 else 0
        all_completed = (completed_count == total_count and total_count > 0)

        # Build direct resume link for all remaining forms in sequence
        resume_url = None
        if next_form_to_resume:
            rem_str = ",".join(remaining_queue[1:]) if len(remaining_queue) > 1 else "dashboard_return"
            resume_url = f"/form/{next_form_to_resume['route']}?client_id={client_id}&remaining_forms={rem_str}"

        pending_assignment = {
            'has_pending': not all_completed,
            'all_completed': all_completed,
            'completed_count': completed_count,
            'total_count': total_count,
            'pct_complete': pct_complete,
            'checklist': battery_checklist,
            'next_form': next_form_to_resume,
            'resume_url': resume_url,
            'diagnosis': (assign_row['diagnosis'] if assign_row else None) or 'MdDS & Vestibular Clinical Protocol'
        }
            
        conn.close()
    except Exception as e:
        print(f"Error loading client protocols, assignments or documents: {e}")
    
    # Load prescribed Home Exercise Program (HEP)
    client_dx = "PPPD"
    if client_data:
        for r in reversed(client_data):
            if r.get('Diagnosis') and str(r.get('Diagnosis')).strip() not in ['', 'nan', 'Pending Evaluation']:
                client_dx = str(r.get('Diagnosis')).strip()
                break
    elif pending_assignment and pending_assignment.get('diagnosis'):
        client_dx = str(pending_assignment.get('diagnosis')).strip()

    prescribed_program = get_client_active_exercises(client_id, fallback_diagnosis=client_dx)

    return render_template('client_dashboard.html', 
                           client_data=client_data, 
                           client_id=client_id, 
                           protocol_settings=protocol_settings, 
                           latest_telemetry=latest_telemetry, 
                           uploaded_docs=uploaded_docs, 
                           pending_assignment=pending_assignment,
                           prescribed_program=prescribed_program,
                           exercise_categories=CLINICAL_EXERCISE_CATEGORIES)

@app.route('/client/<client_id>/progress')
def client_progress(client_id):
    if not session.get('provider_authenticated'):
        return redirect(url_for('provider_login'))
        
    try:
        download_excel_from_onedrive(DATA_FILE)
    except:
        pass
        
    if not os.path.exists(DATA_FILE):
        return "Database not found."
        
    df = pd.read_excel(DATA_FILE).fillna('')
    mask = df['Client_ID'].astype(str) == str(client_id)
    client_df = df[mask].copy()
    
    import ast
    try:
        client_df['Date_Parsed'] = pd.to_datetime(client_df['Date'])
        client_df = client_df.sort_values(by='Date_Parsed')
    except:
        pass
        
    ssq_df = client_df[client_df['Questionnaire'] == 'SSQ']
    hads_df = client_df[client_df['Questionnaire'] == 'HADS']
    
    ssq_labels = []
    ssq_total = []
    ssq_nausea = []
    ssq_oculomotor = []
    ssq_disorientation = []
    
    for _, row in ssq_df.iterrows():
        date_str = str(row['Date']).split(' ')[0] if row['Date'] else 'Unknown'
        ssq_labels.append(date_str)
        try:
            res_dict = ast.literal_eval(str(row['Responses']))
            ssq_total.append(res_dict.get('Total_Severity', 0))
            ssq_nausea.append(res_dict.get('Nausea_Score', 0))
            ssq_oculomotor.append(res_dict.get('Oculomotor_Score', 0))
            ssq_disorientation.append(res_dict.get('Disorientation_Score', 0))
        except:
            ssq_total.append(row['Total_Score'] if pd.notna(row['Total_Score']) else 0)
            ssq_nausea.append(0)
            ssq_oculomotor.append(0)
            ssq_disorientation.append(0)
            
    hads_labels = []
    hads_anxiety = []
    hads_depression = []
    
    for _, row in hads_df.iterrows():
        date_str = str(row['Date']).split(' ')[0] if row['Date'] else 'Unknown'
        hads_labels.append(date_str)
        try:
            res_dict = ast.literal_eval(str(row['Responses']))
            hads_anxiety.append(res_dict.get('HADS_Anxiety', 0))
            hads_depression.append(res_dict.get('HADS_Depression', 0))
        except:
            hads_anxiety.append(0)
            hads_depression.append(0)

    return render_template('client_progress.html', 
                           client_id=client_id,
                           has_ssq=len(ssq_labels) > 0,
                           ssq_labels=ssq_labels,
                           ssq_total=ssq_total,
                           ssq_nausea=ssq_nausea,
                           ssq_oculomotor=ssq_oculomotor,
                           ssq_disorientation=ssq_disorientation,
                           has_hads=len(hads_labels) > 0,
                           hads_labels=hads_labels,
                           hads_anxiety=hads_anxiety,
                           hads_depression=hads_depression)


@app.route('/success')
def success():
    client_id = request.args.get('client_id') or session.get('logged_in_client_id', '')
    if client_id and client_id != 'Unknown Client':
        session['client_authenticated'] = True
        session['logged_in_client_id'] = str(client_id)
    return render_template('success.html', client_id=client_id)

@app.route('/faq')
@app.route('/help')
def faq():
    return render_template('faq.html', lang=session.get('lang', 'en'))

@app.route('/about')
@app.route('/institute')
def about():
    return render_template('about.html', lang=session.get('lang', 'en'))

@app.route('/export')
def export_data():
    return send_file(DATA_FILE, as_attachment=True)

@app.route('/provider/protocol/<client_id>', methods=['GET', 'POST'])
def provider_protocol(client_id):
    if not (session.get('provider_authenticated') or session.get('provider_logged_in')):
        return redirect(url_for('provider_login'))

    conn = get_db_connection()
    c = conn.cursor()
    
    if request.method == 'POST':
        settings = {
            'background_color': request.form.get('background_color'),
            'sphere_color': request.form.get('sphere_color'),
            'particle_spectrum': request.form.get('particle_spectrum'),
            'anchor_aesthetic': request.form.get('anchor_aesthetic'),
            'lux_function': request.form.get('lux_function'),
            'particle_scale': request.form.get('particle_scale'),
            'degaussing_blur': request.form.get('degaussing_blur'),
            'anchor_size': request.form.get('anchor_size'),
            'anchor_eccentric': request.form.get('anchor_eccentric'),
            'fov_zoom': request.form.get('fov_zoom'),
            'dot_count': request.form.get('dot_count'),
            'intervector_washout': request.form.get('intervector_washout'),
            'bypass_mode': request.form.get('bypass_mode'),
            'exposure_time': request.form.get('exposure_time'),
            'final_washout': request.form.get('final_washout'),
            'clinical_positioning': request.form.get('clinical_positioning'),
            'flow_vectors': request.form.get('flow_vectors'),
            'clinical_notes': request.form.get('clinical_notes')
        }
        c.execute('''
            INSERT INTO protocols (client_id, settings_json, last_updated)
            VALUES (?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(client_id) DO UPDATE SET
                settings_json = excluded.settings_json,
                last_updated = CURRENT_TIMESTAMP
        ''', (client_id, json.dumps(settings)))
        conn.commit()
        
        # Generate document
        doc_content = f"Clinical Generator Protocol\nClient: {client_id}\n\n"
        for k, v in settings.items():
            doc_content += f"{k.replace('_', ' ').title()}: {v}\n"
            
        import tempfile
        temp_dir = tempfile.gettempdir()
        filename = f"{client_id}_Optokinetic_Protocol.txt"
        local_path = os.path.join(temp_dir, filename)
        with open(local_path, 'w') as f:
            f.write(doc_content)
            
        try:
            c.execute('SELECT extra_responses, dob FROM assignments WHERE client_id = ? ORDER BY timestamp DESC LIMIT 1', (client_id,))
            row = c.fetchone()
            last_name = client_id
            first_name = ""
            dob = "Unknown"
            if row:
                if row['dob']:
                    dob = row['dob']
                if row['extra_responses']:
                    try:
                        extra = json.loads(row['extra_responses'])
                        if 'Client Name' in extra:
                            parts = extra['Client Name'].split(' ', 1)
                            first_name = parts[0]
                            if len(parts) > 1:
                                last_name = parts[1]
                            else:
                                last_name = ""
                    except:
                        pass
            upload_client_document_to_onedrive(local_path, filename, last_name, first_name, dob)
        except Exception as e:
            print("Failed to upload protocol to OneDrive:", e)
            
        conn.close()
        return render_template('provider_protocol.html', client_id=client_id, settings=settings, success="Protocol saved and uploaded to OneDrive successfully.")
        
    c.execute('SELECT settings_json FROM protocols WHERE client_id = ?', (client_id,))
    row = c.fetchone()
    settings = {}
    if row and row['settings_json']:
        settings = json.loads(row['settings_json'])
    conn.close()
    
    return render_template('provider_protocol.html', client_id=client_id, settings=settings)

@app.route('/api/client/delete', methods=['POST'])
def api_delete_client():
    if not session.get('provider_authenticated'):
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    data = request.get_json(silent=True) or request.form
    client_id = str(data.get('client_id', '')).strip()
    if not client_id:
        return jsonify({"success": False, "error": "Missing client_id"}), 400
        
    try:
        download_excel_from_onedrive(DATA_FILE)
    except Exception as e:
        print("Warning: Could not fetch from OneDrive before delete:", e)
        
    if os.path.exists(DATA_FILE):
        try:
            df = pd.read_excel(DATA_FILE)
            if 'Patient_ID' in df.columns and 'Client_ID' not in df.columns:
                df.rename(columns={'Patient_ID': 'Client_ID'}, inplace=True)
                
            # Filter out all rows matching client_id
            if 'Client_ID' in df.columns:
                df['Client_ID_str'] = df['Client_ID'].astype(str).str.strip()
                initial_count = len(df)
                df = df[df['Client_ID_str'] != client_id]
                df.drop(columns=['Client_ID_str'], inplace=True, errors='ignore')
                df.to_excel(DATA_FILE, index=False)
                
                try:
                    upload_excel_to_onedrive(DATA_FILE)
                except Exception as e:
                    print("Warning: Failed to upload updated Excel to OneDrive:", e)
        except Exception as e:
            return jsonify({"success": False, "error": f"Error updating Excel: {str(e)}"}), 500

    # Also clean up SQLite database entries
    try:
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('DELETE FROM assignments WHERE client_id = ?', (client_id,))
        c.execute('DELETE FROM protocols WHERE client_id = ?', (client_id,))
        c.execute('DELETE FROM uploaded_documents WHERE client_id = ?', (client_id,))
        conn.commit()
        conn.close()
    except Exception as e:
        print("Warning: SQLite delete cleanup error:", e)

    return jsonify({"success": True, "message": f"Client {client_id} and all associated test records were deleted successfully."})

@app.route('/api/client/update_name', methods=['POST'])
def api_update_client_name():
    if not session.get('provider_authenticated'):
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    data = request.get_json(silent=True) or request.form
    client_id = str(data.get('client_id', '')).strip()
    new_name = str(data.get('client_name', '')).strip()
    new_diag = str(data.get('diagnosis', '')).strip()
    
    if not client_id:
        return jsonify({"success": False, "error": "Missing client_id"}), 400
        
    try:
        download_excel_from_onedrive(DATA_FILE)
    except:
        pass
        
    if os.path.exists(DATA_FILE):
        try:
            df = pd.read_excel(DATA_FILE)
            if 'Client_ID' in df.columns:
                mask = df['Client_ID'].astype(str).str.strip() == client_id
                if 'Client_Name' in df.columns and new_name:
                    df.loc[mask, 'Client_Name'] = new_name
                if 'Diagnosis' in df.columns and new_diag:
                    df.loc[mask, 'Diagnosis'] = new_diag
                df.to_excel(DATA_FILE, index=False)
                try:
                    upload_excel_to_onedrive(DATA_FILE)
                except:
                    pass
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 500
            
    return jsonify({"success": True, "message": f"Updated client {client_id} successfully."})

@app.route('/api/database/clean_test_data', methods=['POST'])
def api_clean_test_data():
    if not session.get('provider_authenticated'):
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        download_excel_from_onedrive(DATA_FILE)
    except:
        pass
        
    if not os.path.exists(DATA_FILE):
        return jsonify({"success": False, "error": "Database not found."}), 404
        
    try:
        df = pd.read_excel(DATA_FILE)
        if 'Patient_ID' in df.columns and 'Client_ID' not in df.columns:
            df.rename(columns={'Patient_ID': 'Client_ID'}, inplace=True)
            
        initial_len = len(df)
        # Drop rows with empty or nan client ID
        df = df[df['Client_ID'].notna()]
        df['Client_ID_str'] = df['Client_ID'].astype(str).str.strip().str.lower()
        df = df[~df['Client_ID_str'].isin(['', 'nan', 'none', 'null', 'undefined'])]
        df.drop(columns=['Client_ID_str'], inplace=True, errors='ignore')
        
        # Clean up string 'nan' in Client_Name
        if 'Client_Name' in df.columns:
            df['Client_Name'] = df['Client_Name'].apply(lambda x: '' if str(x).strip().lower() in ['nan', 'none', 'null'] else str(x).strip())
            
        purged = initial_len - len(df)
        df.to_excel(DATA_FILE, index=False)
        
        try:
            upload_excel_to_onedrive(DATA_FILE)
        except Exception as e:
            print("Warning: Failed to upload cleaned Excel to OneDrive:", e)
            
        return jsonify({"success": True, "purged_count": purged, "remaining_count": len(df)})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
