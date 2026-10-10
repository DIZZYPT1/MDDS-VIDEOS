import polib
import os

new_translations = {
    "Which symptoms did you experience today?": {
        'it': "Quali sintomi hai riscontrato oggi?",
        'es': "¿Qué síntomas experimentaste hoy?",
        'fr': "Quels symptômes avez-vous ressentis aujourd'hui ?",
        'pt': "Quais sintomas você sentiu hoje?"
    },
    "Optional": {
        'it': "Facoltativo",
        'es': "Opcional",
        'fr': "Facultatif",
        'pt': "Opcional"
    },
    "Only check these if you feel it is helpful to track them. Skip if it causes anxiety.": {
        'it': "Spunta queste caselle solo se ritieni utile tenerne traccia. Salta se ti causa ansia.",
        'es': "Marca estas opciones solo si crees que es útil hacerles seguimiento. Omítelo si te causa ansiedad.",
        'fr': "Cochez ces cases uniquement si vous pensez qu'il est utile de les suivre. Passez si cela provoque de l'anxiété.",
        'pt': "Marque estas opções apenas se achar útil acompanhá-las. Pule se causar ansiedade."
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

print("New Checkbox Translations Applied.")
