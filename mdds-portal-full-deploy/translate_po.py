import polib
import os

translations = {
    'es': {
        'Client Information': 'Información del Cliente',
        'Date of Birth': 'Fecha de Nacimiento',
        'Age': 'Edad',
        'Gender': 'Género',
        'Client Code:': 'Código de Cliente:',
        'Diagnosis Code:': 'Código de Diagnóstico:',
        'Submit Questionnaire': 'Enviar Cuestionario',
        'Next Questionnaire': 'Siguiente Cuestionario',
        'Select...': 'Seleccionar...',
        'Male': 'Masculino',
        'Female': 'Femenino',
        'Other': 'Otro',
        'Zero Øut Method™ Portal': 'Portal Zero Øut Method™',
        'Provider Dashboard': 'Panel del Proveedor',
        'Assign Questionnaires': 'Asignar Cuestionarios',
        'Client Management': 'Gestión de Clientes',
        'Select forms to assign and generate a secure, sequentially routed link for your client.': 'Seleccione formularios para asignar y genere un enlace seguro para su cliente.',
        'Provider Assessments': 'Evaluaciones del Proveedor',
        'Complete clinical evaluations and checklists for your clients during or after visits.': 'Complete evaluaciones clínicas para sus clientes.',
        'Sensory Strategy Checklist': 'Lista de Estrategias Sensoriales',
        'Recent Submissions': 'Envíos Recientes',
        'Latest form submissions securely saved to your OneDrive database.': 'Últimos envíos guardados de forma segura en OneDrive.',
        'View All': 'Ver Todo'
    },
    'fr': {
        'Client Information': 'Informations sur le Client',
        'Date of Birth': 'Date de Naissance',
        'Age': 'Âge',
        'Gender': 'Genre',
        'Client Code:': 'Code Client:',
        'Diagnosis Code:': 'Code de Diagnostic:',
        'Submit Questionnaire': 'Soumettre le Questionnaire',
        'Next Questionnaire': 'Questionnaire Suivant',
        'Select...': 'Sélectionner...',
        'Male': 'Homme',
        'Female': 'Femme',
        'Other': 'Autre',
        'Zero Øut Method™ Portal': 'Portail Zero Øut Method™',
        'Provider Dashboard': 'Tableau de Bord du Fournisseur',
        'Assign Questionnaires': 'Attribuer des Questionnaires',
        'Client Management': 'Gestion des Clients',
        'Select forms to assign and generate a secure, sequentially routed link for your client.': 'Sélectionnez des formulaires à assigner et générez un lien sécurisé pour votre client.',
        'Provider Assessments': 'Évaluations du Fournisseur',
        'Complete clinical evaluations and checklists for your clients during or after visits.': 'Effectuez des évaluations cliniques pour vos clients.',
        'Sensory Strategy Checklist': 'Liste de Stratégies Sensorielles',
        'Recent Submissions': 'Soumissions Récentes',
        'Latest form submissions securely saved to your OneDrive database.': 'Dernières soumissions enregistrées en toute sécurité dans OneDrive.',
        'View All': 'Voir Tout'
    },
    'it': {
        'Client Information': 'Informazioni sul Cliente',
        'Date of Birth': 'Data di Nascita',
        'Age': 'Età',
        'Gender': 'Genere',
        'Client Code:': 'Codice Cliente:',
        'Diagnosis Code:': 'Codice Diagnosi:',
        'Submit Questionnaire': 'Invia Questionario',
        'Next Questionnaire': 'Questionario Successivo',
        'Select...': 'Seleziona...',
        'Male': 'Maschio',
        'Female': 'Femmina',
        'Other': 'Altro',
        'Zero Øut Method™ Portal': 'Portale Zero Øut Method™',
        'Provider Dashboard': 'Dashboard del Fornitore',
        'Assign Questionnaires': 'Assegna Questionari',
        'Client Management': 'Gestione Clienti',
        'Select forms to assign and generate a secure, sequentially routed link for your client.': 'Seleziona i moduli da assegnare e genera un collegamento sicuro per il tuo cliente.',
        'Provider Assessments': 'Valutazioni del Fornitore',
        'Complete clinical evaluations and checklists for your clients during or after visits.': 'Completa le valutazioni cliniche per i tuoi clienti.',
        'Sensory Strategy Checklist': 'Lista di Controllo delle Strategie Sensoriali',
        'Recent Submissions': 'Invii Recenti',
        'Latest form submissions securely saved to your OneDrive database.': 'Ultimi invii salvati in modo sicuro su OneDrive.',
        'View All': 'Mostra Tutto'
    },
    'pt': {
        'Client Information': 'Informações do Cliente',
        'Date of Birth': 'Data de Nascimento',
        'Age': 'Idade',
        'Gender': 'Gênero',
        'Client Code:': 'Código do Cliente:',
        'Diagnosis Code:': 'Código de Diagnóstico:',
        'Submit Questionnaire': 'Enviar Questionário',
        'Next Questionnaire': 'Próximo Questionário',
        'Select...': 'Selecionar...',
        'Male': 'Masculino',
        'Female': 'Feminino',
        'Other': 'Outro',
        'Zero Øut Method™ Portal': 'Portal Zero Øut Method™',
        'Provider Dashboard': 'Painel do Provedor',
        'Assign Questionnaires': 'Atribuir Questionários',
        'Client Management': 'Gestão de Clientes',
        'Select forms to assign and generate a secure, sequentially routed link for your client.': 'Selecione os formulários para atribuir e gere um link seguro para o seu cliente.',
        'Provider Assessments': 'Avaliações do Provedor',
        'Complete clinical evaluations and checklists for your clients during or after visits.': 'Conclua as avaliações clínicas para os seus clientes.',
        'Sensory Strategy Checklist': 'Lista de Verificação de Estratégias Sensoriais',
        'Recent Submissions': 'Envios Recentes',
        'Latest form submissions securely saved to your OneDrive database.': 'Últimos envios salvos de forma segura no OneDrive.',
        'View All': 'Ver Tudo'
    }
}

base_dir = r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\translations'
for lang in ['es', 'fr', 'it', 'pt']:
    po_path = os.path.join(base_dir, lang, 'LC_MESSAGES', 'messages.po')
    if os.path.exists(po_path):
        po = polib.pofile(po_path)
        for entry in po:
            if entry.msgid in translations[lang]:
                entry.msgstr = translations[lang][entry.msgid]
        po.save()
