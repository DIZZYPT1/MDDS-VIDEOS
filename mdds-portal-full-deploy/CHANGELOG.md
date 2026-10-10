# THE ZERO ØUT METHOD™ — CLINICAL PORTAL RELEASE CHANGELOG

## [v3.9.2] — 2026-10-10

### 🥽 VR Goggles Darkness (Eyes Open) Balance Paradigm Shift
1. **Clinical Rejection of Eyelid Closure in CTSIB Balance Testing**:
   - Updated Condition 2 (`C2`) and Condition 5 (`C5`) across `templates/ctsib.html`, `item_intelligence.py`, and `exercise_library.py` to require **VR Goggles Darkness with Eyes OPEN**.
   - Preserves primary gaze alignment, suppresses **Bell's phenomenon** (reflexive upward/inward globe drift), eliminates eyelid trigeminal somatosensory tactile anchoring, and enforces authentic 0-lux scotopic zero.

2. **Master Clinical & Technical Protocol Treatise**:
   - Authored `VR_GOGGLES_EYES_OPEN_DARKNESS_BALANCE_PROTOCOL.md` detailing the 4 cascading neurobiological distinctions, symmetrical CTSIB equations, and patient administration procedures.
   - Updated `Zero_Out_Method_Master_FAQ.md` Section 4 with Q4.4 and updated `templates/faq.html` with interactive accordion guidance for patients and clinicians.

3. **Production Sync & Release Packaging**:
   - Version stamped to `v3.9.2 (Build 2026-10-10)`.
   - Cleaned, synced, and rebuilt GitHub release packages and zip archives.

---

## [v3.9.1] — 2026-10-09

### 📱 iOS / Mobile Setup & Patient Knowledgebase Expansion
1. **iPhone Safari "Add to Home Screen" Interactive Troubleshooting Guide**:
   - Integrated a complete 4-step iOS guide into `templates/faq.html` with interactive category filtering (`iPhone & Mobile Setup`) and search indexing.
   - Clarified in-app web viewer restrictions (e.g. Mail, Gmail, WhatsApp, Facebook) vs. standalone Safari.
   - Added detailed "Edit Actions..." and Apple Screen Time content restriction troubleshooting steps.

2. **Standalone Clinical & Technical Master Documentation**:
   - Generated `IPHONE_SAFARI_ADD_TO_HOME_SCREEN_GUIDE.md` and HTML edition (`IPHONE_SAFARI_ADD_TO_HOME_SCREEN_GUIDE.html`) for deployment to Bluehost and direct patient distribution.
   - Updated `Zero_Out_Method_Master_FAQ.md` Section 2 with complete mobile setup instructions and cross-platform verification steps.

3. **Production Sync & Release Packaging**:
   - Version stamped to `v3.9.1 (Build 2026-10-09)` across backend endpoints and UI templates.
   - Cleaned, synced, and verified deployment bundle in `C:\Users\being\Downloads\GITHUB_UPLOAD_READY_v3.9` and release zip archives.

---

## [v3.9.0] — 2026-10-08

### 🚀 Major Upgrades & New Features
1. **Clinical Home Exercise Program (HEP) Prescriber (`exercise_library.py` & `prescribe_exercises.html`)**:
   - Master 6-system clinical library (Reverse Grounding, Gaze Stability/VOR, Cervico-Ocular JPE/CPI, Brock String Vergence, OPK Visual Habituation, Mayer Wave Reset).
   - 1-Click Protocol Presets for **PPPD**, **MdDS**, **Vestibular Hypofunction**, and **Post-Concussion (PCS)**.
   - Prescribed exercise cards embedded natively in `client_dashboard.html` with video guides, dosage pills, and daily completion tracking.

2. **Live Phone Generator Telemetry Matrix & Anomaly Guard**:
   - Ingestion of 50+ real-time variables from patient phones/headsets (`POST /api/telemetry/generator-session`).
   - Glowing Red Safety Anomaly Alert when patient settings exceed safe boundaries (e.g. Lux > 35%, Speed > 10°/s).

3. **Intelligent Queue & Battery Resumption Engine**:
   - Seamless token routing (`/start/<token>`) that dynamically checks patient completion and routes to pending questionnaires or dashboard.
   - Non-blocking asynchronous medical document uploading with daemon thread execution to eliminate browser freeze.

4. **VSS Questionnaire Naming & Checkoff Fix**:
   - Broadened regex and string matching for Vertigo Symptom Scale (`VSS`, `VERTIGO SYMPTOM SCALE`, `SYMPTOM SEVERITY SCALE`) ensuring 100% immediate checkoff on client dashboards.

5. **Global Version Control & Metadata Context Processor**:
   - Stamped `v3.9.0 (Build 2026-10-08)` across all UI templates and exposed `/api/version` JSON endpoint.

---

## [v3.8.0] — 2026-09-30
- Initial full-deploy package with Microsoft Graph API OneDrive cloud persistence.
- Multilingual i18n support (EN, ES, FR, IT, PT).
- Item Intelligence analytics engine.
