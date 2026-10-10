import glob
import os

replacements = {
    'Client Information': "{{ _('Client Information') }}",
    'Date of Birth': "{{ _('Date of Birth') }}",
    'Age': "{{ _('Age') }}",
    'Gender': "{{ _('Gender') }}",
    'Client Code:': "{{ _('Client Code:') }}",
    'Diagnosis Code:': "{{ _('Diagnosis Code:') }}",
    'Submit Questionnaire': "{{ _('Submit Questionnaire') }}",
    'Next Questionnaire': "{{ _('Next Questionnaire') }}",
    '<option value="">Select...</option>': '<option value="">{{ _("Select...") }}</option>',
    '<option value="Male">Male</option>': '<option value="Male">{{ _("Male") }}</option>',
    '<option value="Female">Female</option>': '<option value="Female">{{ _("Female") }}</option>',
    '<option value="Other">Other</option>': '<option value="Other">{{ _("Other") }}</option>',
    'Zero Øut Method™ Portal': "{{ _('Zero Øut Method™ Portal') }}",
    'Provider Dashboard': "{{ _('Provider Dashboard') }}",
    'Assign Questionnaires': "{{ _('Assign Questionnaires') }}"
}

for f in glob.glob(r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\templates\*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
        
    for k, v in replacements.items():
        if v not in content: # Avoid double wrapping
            content = content.replace(k, v)
        
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
