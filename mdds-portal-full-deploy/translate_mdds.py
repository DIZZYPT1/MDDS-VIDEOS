import polib
import os

new_translations = {
    "MdDS Daily Check-in": {
        'it': "Check-in Giornaliero MdDS",
        'es': "Check-in Diario MdDS",
        'fr': "Check-in Quotidien MdDS",
        'pt': "Check-in Diário MdDS"
    },
    "Track your symptoms and triggers": {
        'it': "Tieni traccia dei tuoi sintomi e fattori scatenanti",
        'es': "Haz un seguimiento de tus síntomas y desencadenantes",
        'fr': "Suivez vos symptômes et déclencheurs",
        'pt': "Acompanhe seus sintomas e gatilhos"
    },
    "A Gentle Reminder:": {
        'it': "Un Promemoria Gentile:",
        'es': "Un Amable Recordatorio:",
        'fr': "Un Petit Rappel :",
        'pt': "Um Lembrete Gentil:"
    },
    "Healing is a journey. It is important to log your symptoms, but it is equally important to have downtime. Try not to become hypervigilant. Fill this out, take a deep breath, and let it go.": {
        'it': "La guarigione è un viaggio. È importante annotare i sintomi, ma è altrettanto importante rilassarsi. Cerca di non diventare ipervigile. Compila questo, fai un respiro profondo e lascialo andare.",
        'es': "Sanar es un viaje. Es importante registrar tus síntomas, pero es igualmente importante descansar. Intenta no volverte hipervigilante. Completa esto, respira profundo y déjalo ir.",
        'fr': "La guérison est un voyage. Il est important de noter vos symptômes, mais il est tout aussi important de se détendre. Essayez de ne pas devenir hypervigilant. Remplissez ceci, respirez profondément et laissez aller.",
        'pt': "A cura é uma jornada. É importante registrar seus sintomas, mas é igualmente importante descansar. Tente não se tornar hipervigilante. Preencha isso, respire fundo e deixe ir."
    },
    "Date of Log": {
        'it': "Data del Log",
        'es': "Fecha del Registro",
        'fr': "Date du Journal",
        'pt': "Data do Registro"
    },
    "Overall Symptom Severity": {
        'it': "Gravità Complessiva dei Sintomi",
        'es': "Gravedad General de los Síntomas",
        'fr': "Gravité Globale des Symptômes",
        'pt': "Gravidade Geral dos Sintomas"
    },
    "0 = No symptoms, 10 = Worst possible symptoms": {
        'it': "0 = Nessun sintomo, 10 = Peggior sintomo possibile",
        'es': "0 = Sin síntomas, 10 = Peores síntomas posibles",
        'fr': "0 = Aucun symptôme, 10 = Pires symptômes possibles",
        'pt': "0 = Sem sintomas, 10 = Piores sintomas possíveis"
    },
    "Which symptoms did you experience today?": {
        'it': "Quali sintomi hai provato oggi?",
        'es': "¿Qué síntomas experimentaste hoy?",
        'fr': "Quels symptômes avez-vous ressentis aujourd'hui ?",
        'pt': "Quais sintomas você experimentou hoje?"
    },
    "Select all that apply.": {
        'it': "Seleziona tutto ciò che si applica.",
        'es': "Seleccione todo lo que corresponda.",
        'fr': "Sélectionnez tout ce qui s'applique.",
        'pt': "Selecione tudo que se aplica."
    },
    "Rocking (Forward & Backward)": {
        'it': "Dondolio (Avanti e Indietro)",
        'es': "Balanceo (Adelante y Atrás)",
        'fr': "Balancement (Avant et Arrière)",
        'pt': "Balanço (Para Frente e Para Trás)"
    },
    "Swaying (Side to Side)": {
        'it': "Oscillazione (Da un lato all'altro)",
        'es': "Oscilación (De lado a lado)",
        'fr': "Oscillation (D'un côté à l'autre)",
        'pt': "Oscilação (De um lado para o outro)"
    },
    "Bobbing (Up & Down)": {
        'it': "Sussulto (Su e Giù)",
        'es': "Saltos (Arriba y Abajo)",
        'fr': "Sautillement (Haut et Bas)",
        'pt': "Saltos (Para Cima e Para Baixo)"
    },
    "Gravitational Pull / Sinking": {
        'it': "Forza di Gravità / Sensazione di Sprofondamento",
        'es': "Atracción Gravitacional / Sensación de Hundimiento",
        'fr': "Attraction Gravitationnelle / Sensation de Naufrage",
        'pt': "Atração Gravitacional / Sensação de Afundamento"
    },
    "Imbalance / Unsteadiness": {
        'it': "Squilibrio / Instabilità",
        'es': "Desequilibrio / Inestabilidad",
        'fr': "Déséquilibre / Instabilité",
        'pt': "Desequilíbrio / Instabilidade"
    },
    "Brain Fog / Cognitive Issues": {
        'it': "Nebbia Mentale / Problemi Cognitivi",
        'es': "Niebla Mental / Problemas Cognitivos",
        'fr': "Brouillard Cérébral / Problèmes Cognitifs",
        'pt': "Névoa Mental / Problemas Cognitivos"
    },
    "Extreme Fatigue": {
        'it': "Fatica Estrema",
        'es': "Fatiga Extrema",
        'fr': "Fatigue Extrême",
        'pt': "Fadiga Extrema"
    },
    "Visual-Motion Sensitivity": {
        'it': "Sensibilità Visivo-Motoria",
        'es': "Sensibilidad Visual-Motora",
        'fr': "Sensibilité Visio-Motrice",
        'pt': "Sensibilidade Visual-Motora"
    },
    "Ear Fullness / Tinnitus": {
        'it': "Pienezza Auricolare / Acufene",
        'es': "Plenitud en el Oído / Tinnitus",
        'fr': "Sensation d'Oreille Bouchée / Acouphènes",
        'pt': "Plenitude Auricular / Zumbido"
    },
    "Increased Anxiety / Stress": {
        'it': "Ansia / Stress Aumentati",
        'es': "Ansiedad / Estrés Aumentados",
        'fr': "Anxiété / Stress Accrus",
        'pt': "Ansiedade / Estresse Aumentados"
    },
    "Activities, Timings, & Triggers": {
        'it': "Attività, Orari e Fattori Scatenanti",
        'es': "Actividades, Horarios y Desencadenantes",
        'fr': "Activités, Horaires et Déclencheurs",
        'pt': "Atividades, Horários e Gatilhos"
    },
    "Detail what you did, at what time, and what triggers happened (e.g., \"Walking fast at 2 PM flared symptoms to a 7\").": {
        'it': "Dettaglia cosa hai fatto, a che ora, e quali scatenanti si sono verificati (es. \"Camminare velocemente alle 14:00 ha scatenato i sintomi fino a 7\").",
        'es': "Detalla qué hiciste, a qué hora y qué desencadenantes ocurrieron (ej. \"Caminar rápido a las 2 PM aumentó los síntomas a 7\").",
        'fr': "Détaillez ce que vous avez fait, à quelle heure et quels déclencheurs se sont produits (ex. \"Marcher vite à 14h a déclenché des symptômes à 7\").",
        'pt': "Detalhe o que você fez, a que horas e quais gatilhos ocorreram (ex. \"Caminhar rápido às 14h aumentou os sintomas para 7\")."
    },
    "Type your detailed log here...": {
        'it': "Digita qui il tuo log dettagliato...",
        'es': "Escribe aquí tu registro detallado...",
        'fr': "Tapez votre journal détaillé ici...",
        'pt': "Digite seu registro detalhado aqui..."
    },
    "Securely Submit Daily Log": {
        'it': "Invia in Sicurezza il Log Giornaliero",
        'es': "Enviar de Forma Segura el Registro Diario",
        'fr': "Soumettre en Toute Sécurité le Journal Quotidien",
        'pt': "Enviar com Segurança o Registro Diário"
    },
    "Client Code:": {
        'it': "Codice Cliente:",
        'es': "Código de Cliente:",
        'fr': "Code Client:",
        'pt': "Código do Cliente:"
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

print("New MdDS Daily Log Translations Applied.")
