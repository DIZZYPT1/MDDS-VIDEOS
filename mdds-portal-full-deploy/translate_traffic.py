import polib
import os

new_translations = {
    "A low-stress space to log your day": {
        'it': "Uno spazio tranquillo per registrare la tua giornata",
        'es': "Un espacio sin estrés para registrar tu día",
        'fr': "Un espace sans stress pour enregistrer votre journée",
        'pt': "Um espaço sem estresse para registrar seu dia"
    },
    "Healing is a journey. It is important to log your symptoms, but it is equally important to have downtime. Try not to become hypervigilant. Pick a color, take a deep breath, and let it go.": {
        'it': "La guarigione è un viaggio. È importante annotare i sintomi, ma è altrettanto importante rilassarsi. Cerca di non diventare ipervigile. Scegli un colore, fai un respiro profondo e lascialo andare.",
        'es': "Sanar es un viaje. Es importante registrar tus síntomas, pero es igualmente importante descansar. Intenta no volverte hipervigilante. Elige un color, respira profundo y déjalo ir.",
        'fr': "La guérison est un voyage. Il est important de noter vos symptômes, mais il est tout aussi important de se détendre. Essayez de ne pas devenir hypervigilant. Choisissez une couleur, respirez profondément et laissez aller.",
        'pt': "A cura é uma jornada. É importante registrar seus sintomas, mas é igualmente importante descansar. Tente não se tornar hipervigilante. Escolha uma cor, respire fundo e deixe ir."
    },
    "We recommend logging once at the end of the day.": {
        'it': "Consigliamo di registrare una volta a fine giornata.",
        'es': "Recomendamos registrar una vez al final del día.",
        'fr': "Nous recommandons d'enregistrer une fois à la fin de la journée.",
        'pt': "Recomendamos registrar uma vez no final do dia."
    },
    "How was your overall day?": {
        'it': "Com'è andata la tua giornata in generale?",
        'es': "¿Cómo estuvo tu día en general?",
        'fr': "Comment s'est passée votre journée en général ?",
        'pt': "Como foi o seu dia no geral?"
    },
    "Don't overthink it. Just pick the general feeling.": {
        'it': "Non pensarci troppo. Scegli solo la sensazione generale.",
        'es': "No lo pienses demasiado. Solo elige la sensación general.",
        'fr': "N'y pensez pas trop. Choisissez simplement le sentiment général.",
        'pt': "Não pense muito. Apenas escolha o sentimento geral."
    },
    "Good / Mild": {
        'it': "Buono / Lieve",
        'es': "Bueno / Leve",
        'fr': "Bon / Léger",
        'pt': "Bom / Leve"
    },
    "Symptoms were minimal or highly manageable.": {
        'it': "I sintomi erano minimi o altamente gestibili.",
        'es': "Los síntomas fueron mínimos o muy manejables.",
        'fr': "Les symptômes étaient minimes ou très gérables.",
        'pt': "Os sintomas foram mínimos ou altamente gerenciáveis."
    },
    "Moderate": {
        'it': "Moderato",
        'es': "Moderado",
        'fr': "Modéré",
        'pt': "Moderado"
    },
    "Symptoms were present and somewhat distracting.": {
        'it': "I sintomi erano presenti e in qualche modo fonte di distrazione.",
        'es': "Los síntomas estuvieron presentes y algo distractores.",
        'fr': "Les symptômes étaient présents et quelque peu distrayants.",
        'pt': "Os sintomas estavam presentes e um pouco perturbadores."
    },
    "Severe Flare": {
        'it': "Forte Riacutizzazione",
        'es': "Brote Severo",
        'fr': "Poussée Sévère",
        'pt': "Crise Severa"
    },
    "Symptoms were highly disruptive to my day.": {
        'it': "I sintomi sono stati molto dirompenti per la mia giornata.",
        'es': "Los síntomas fueron muy perjudiciales para mi día.",
        'fr': "Les symptômes ont été très perturbateurs pour ma journée.",
        'pt': "Os sintomas foram altamente perturbadores para o meu dia."
    },
    "Please select a color above.": {
        'it': "Si prega di selezionare un colore sopra.",
        'es': "Por favor, seleccione un color arriba.",
        'fr': "Veuillez sélectionner une couleur ci-dessus.",
        'pt': "Por favor, selecione uma cor acima."
    },
    "Activities & Triggers (Optional)": {
        'it': "Attività e Fattori Scatenanti (Facoltativo)",
        'es': "Actividades y Desencadenantes (Opcional)",
        'fr': "Activités et Déclencheurs (Facultatif)",
        'pt': "Atividades e Gatilhos (Opcional)"
    },
    "Briefly note any significant activities or triggers (e.g., \"Fluorescent lights at store made me Yellow\").": {
        'it': "Annota brevemente eventuali attività o fattori scatenanti (es. \"Le luci del supermercato mi hanno fatto diventare Giallo\").",
        'es': "Anota brevemente cualquier actividad o desencadenante (ej. \"Las luces fluorescentes en la tienda me pusieron Amarillo\").",
        'fr': "Notez brièvement toute activité ou déclencheur (ex. \"Les lumières du magasin m'ont rendu Jaune\").",
        'pt': "Anote brevemente qualquer atividade ou gatilho (ex. \"As luzes do supermercado me deixaram Amarelo\")."
    },
    "Type your notes here...": {
        'it': "Digita qui i tuoi appunti...",
        'es': "Escribe tus notas aquí...",
        'fr': "Tapez vos notes ici...",
        'pt': "Digite suas notas aqui..."
    },
    "Ready for today's check-in?": {
        'it': "Pronto per il check-in di oggi?",
        'es': "¿Listo para el check-in de hoy?",
        'fr': "Prêt pour le check-in d'aujourd'hui ?",
        'pt': "Pronto para o check-in de hoje?"
    },
    "Take a moment to log your symptoms. Your 3D graph will update instantly.": {
        'it': "Prenditi un momento per registrare i tuoi sintomi. Il tuo grafico 3D si aggiornerà all'istante.",
        'es': "Tómate un momento para registrar tus síntomas. Tu gráfico 3D se actualizará al instante.",
        'fr': "Prenez un moment pour enregistrer vos symptômes. Votre graphique 3D se mettra à jour instantanément.",
        'pt': "Reserve um momento para registrar seus sintomas. Seu gráfico 3D será atualizado instantaneamente."
    },
    "Start Daily Check-in": {
        'it': "Inizia il Check-in Giornaliero",
        'es': "Iniciar Check-in Diario",
        'fr': "Démarrer le Check-in Quotidien",
        'pt': "Iniciar Check-in Diário"
    }
}


base_dir = r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\translations'
for lang in ['es', 'fr', 'it', 'pt']:
    po_path = os.path.join(base_dir, lang, 'LC_MESSAGES', 'messages.po')
    if os.path.exists(po_path):
        po = polib.pofile(po_path)
        for entry in po:
            if entry.msgid in new_translations and lang in new_translations[entry.msgid]:
                entry.msgstr = new_translations[entry.msgid][lang]
        po.save()

print("New Traffic Light Translations Applied.")
