import polib
import os

tsk_translations = {
    "Tampa Scale for Kinesiophobia": {
        'it': "Scala di Kinesiofobia di Tampa",
        'es': "Escala de Kinesiofobia de Tampa",
        'fr': "Échelle de Kinésiophobie de Tampa",
        'pt': "Escala de Cinesiofobia de Tampa"
    },
    "Modified for Dizziness (TSK-D)": {
        'it': "Modificata per le Vertigini (TSK-D)",
        'es': "Modificada para Mareos (TSK-D)",
        'fr': "Modifiée pour les Vertiges (TSK-D)",
        'pt': "Modificada para Tontura (TSK-D)"
    },
    "Please rate the following statements based on your current experience with dizziness and imbalance by selecting the answer that best describes your feelings.": {
        'it': "Si prega di valutare le seguenti affermazioni in base alla propria esperienza attuale con vertigini e squilibrio selezionando la risposta che meglio descrive i propri sentimenti.",
        'es': "Por favor, evalúe las siguientes afirmaciones según su experiencia actual con mareos y desequilibrio seleccionando la respuesta que mejor describa sus sentimientos.",
        'fr': "Veuillez évaluer les affirmations suivantes en fonction de votre expérience actuelle avec les vertiges et le déséquilibre en sélectionnant la réponse qui décrit le mieux vos sentiments.",
        'pt': "Por favor, avalie as seguintes afirmações com base na sua experiência atual com tontura e desequilíbrio, selecionando a resposta que melhor descreve os seus sentimentos."
    },
    "Strongly Disagree": {
        'it': "Fortemente in Disaccordo",
        'es': "Totalmente en Desacuerdo",
        'fr': "Fortement en Désaccord",
        'pt': "Totalmente Discordo"
    },
    "Disagree": {
        'it': "In Disaccordo",
        'es': "En Desacuerdo",
        'fr': "Pas d'accord",
        'pt': "Discordo"
    },
    "Agree": {
        'it': "D'accordo",
        'es': "De Acuerdo",
        'fr': "D'accord",
        'pt': "Concordo"
    },
    "Strongly Agree": {
        'it': "Fortemente D'accordo",
        'es': "Totalmente de Acuerdo",
        'fr': "Tout à fait d'accord",
        'pt': "Totalmente Concordo"
    },
    "I am afraid that I might injure myself if I exercise.": {
        'it': "Ho paura di potermi fare male se faccio esercizio.",
        'es': "Tengo miedo de poder lastimarme si hago ejercicio.",
        'fr': "J'ai peur de me blesser si je fais de l'exercice.",
        'pt': "Tenho medo de me machucar se fizer exercícios."
    },
    "If I were to try to overcome it, my dizziness would increase.": {
        'it': "Se cercassi di superarlo, le mie vertigini aumenterebbero.",
        'es': "Si intentara superarlo, mis mareos aumentarían.",
        'fr': "Si j'essayais de le surmonter, mes vertiges augmenteraient.",
        'pt': "Se eu tentasse superar, minha tontura aumentaria."
    },
    "My body is telling me I have something dangerously wrong.": {
        'it': "Il mio corpo mi sta dicendo che ho qualcosa di pericolosamente sbagliato.",
        'es': "Mi cuerpo me está diciendo que tengo algo peligrosamente mal.",
        'fr': "Mon corps me dit que j'ai quelque chose de dangereusement faux.",
        'pt': "Meu corpo está me dizendo que tenho algo perigosamente errado."
    },
    "My dizziness would probably be relieved if I were to exercise.": {
        'it': "Le mie vertigini probabilmente si allevierebbero se facessi esercizio.",
        'es': "Mis mareos probablemente se aliviarían si hiciera ejercicio.",
        'fr': "Mes vertiges seraient probablement soulagés si je faisais de l'exercice.",
        'pt': "Minha tontura provavelmente seria aliviada se eu fizesse exercícios."
    },
    "People are not taking my medical condition seriously enough.": {
        'it': "Le persone non stanno prendendo abbastanza sul serio la mia condizione medica.",
        'es': "Las personas no están tomando mi condición médica lo suficientemente en serio.",
        'fr': "Les gens ne prennent pas ma condition médicale assez au sérieux.",
        'pt': "As pessoas não estão levando minha condição médica a sério o suficiente."
    },
    "My accident has put my body at risk for the rest of my life.": {
        'it': "Il mio incidente ha messo a rischio il mio corpo per il resto della mia vita.",
        'es': "Mi accidente ha puesto mi cuerpo en riesgo por el resto de mi vida.",
        'fr': "Mon accident a mis mon corps en danger pour le reste de ma vie.",
        'pt': "Meu acidente colocou meu corpo em risco pelo resto da minha vida."
    },
    "Dizziness always means I have injured my body.": {
        'it': "Le vertigini significano sempre che ho ferito il mio corpo.",
        'es': "Los mareos siempre significan que he lesionado mi cuerpo.",
        'fr': "Les vertiges signifient toujours que j'ai blessé mon corps.",
        'pt': "A tontura sempre significa que lesionei meu corpo."
    },
    "Just because something aggravates my dizziness does not mean it is dangerous.": {
        'it': "Solo perché qualcosa aggrava le mie vertigini non significa che sia pericoloso.",
        'es': "Solo porque algo agrava mis mareos no significa que sea peligroso.",
        'fr': "Ce n\'est pas parce que quelque chose aggrave mes vertiges que c\'est dangereux.",
        'pt': "Só porque algo agrava a minha tontura não significa que seja perigoso."
    },
    "I am afraid that I might injure myself accidentally.": {
        'it': "Ho paura di potermi fare male accidentalmente.",
        'es': "Tengo miedo de poder lastimarme accidentalmente.",
        'fr': "J'ai peur de me blesser accidentellement.",
        'pt': "Tenho medo de me machucar acidentalmente."
    },
    "Simply being careful that I do not make any unnecessary movements is the safest thing I can do to prevent my dizziness from worsening.": {
        'it': "Stare semplicemente attento a non fare movimenti non necessari è la cosa più sicura che posso fare per evitare che le mie vertigini peggiorino.",
        'es': "Simplemente tener cuidado de no hacer movimientos innecesarios es lo más seguro que puedo hacer para evitar que mis mareos empeoren.",
        'fr': "Faire simplement attention à ne faire aucun mouvement inutile est la chose la plus sûre que je puisse faire pour empêcher mes vertiges de s\'aggraver.",
        'pt': "Simplesmente ter cuidado para não fazer nenhum movimento desnecessário é a coisa mais segura que posso fazer para evitar que a minha tontura piore."
    },
    "I would not have this much dizziness if there were not something potentially dangerous going on in my body.": {
        'it': "Non avrei così tante vertigini se non ci fosse qualcosa di potenzialmente pericoloso in corso nel mio corpo.",
        'es': "No tendría tantos mareos si no hubiera algo potencialmente peligroso sucediendo en mi cuerpo.",
        'fr': "Je n'aurais pas autant de vertiges s'il n'y avait pas quelque chose de potentiellement dangereux qui se passait dans mon corps.",
        'pt': "Eu não teria tanta tontura se não houvesse algo potencialmente perigoso acontecendo em meu corpo."
    },
    "Although my condition is dizzying, I would be better off if I were physically active.": {
        'it': "Sebbene la mia condizione provochi vertigini, starei meglio se fossi fisicamente attivo.",
        'es': "Aunque mi condición produce mareos, estaría mejor si fuera físicamente activo.",
        'fr': "Bien que ma condition donne des vertiges, je serais mieux si j\'étais physiquement actif.",
        'pt': "Embora minha condição seja de tontura, eu estaria melhor se fosse fisicamente ativo."
    },
    "Dizziness lets me know when to stop exercising so that I do not injure myself.": {
        'it': "Le vertigini mi fanno capire quando smettere di fare esercizio in modo da non farmi male.",
        'es': "Los mareos me avisan cuándo dejar de hacer ejercicio para no lastimarme.",
        'fr': "Les vertiges me font savoir quand arrêter de faire de l'exercice afin de ne pas me blesser.",
        'pt': "A tontura me permite saber quando parar de me exercitar para que eu não me machuque."
    },
    "It is really not safe for a person with a condition like mine to be physically active.": {
        'it': "Non è davvero sicuro per una persona con una condizione come la mia essere fisicamente attiva.",
        'es': "Realmente no es seguro para una persona con una condición como la mía ser físicamente activa.",
        'fr': "Il n\'est vraiment pas sûr pour une personne atteinte d\'une maladie comme la mienne d\'être physiquement active.",
        'pt': "Realmente não é seguro para uma pessoa com uma condição como a minha ser fisicamente ativa."
    },
    "I cannot do all the things normal people do because it is too easy for me to get injured.": {
        'it': "Non posso fare tutte le cose che fanno le persone normali perché è troppo facile per me farmi male.",
        'es': "No puedo hacer todas las cosas que hace la gente normal porque es demasiado fácil para mí lastimarme.",
        'fr': "Je ne peux pas faire toutes les choses que les gens normaux font parce qu'il m'est trop facile de me blesser.",
        'pt': "Não posso fazer todas as coisas que as pessoas normais fazem porque é muito fácil para mim me machucar."
    },
    "Even though something is causing me a lot of dizziness, I do not think it is actually dangerous.": {
        'it': "Anche se qualcosa mi causa molte vertigini, non credo che sia effettivamente pericoloso.",
        'es': "Aunque algo me está causando muchos mareos, no creo que sea realmente peligroso.",
        'fr': "Même si quelque chose me cause beaucoup de vertiges, je ne pense pas que ce soit réellement dangereux.",
        'pt': "Mesmo que algo esteja me causando muita tontura, não acho que seja realmente perigoso."
    },
    "No one should have to exercise when he/she is dizzy.": {
        'it': "Nessuno dovrebbe essere costretto a fare esercizio quando ha le vertigini.",
        'es': "Nadie debería tener que hacer ejercicio cuando está mareado.",
        'fr': "Personne ne devrait avoir à faire de l'exercice lorsqu'il/elle est étourdi(e).",
        'pt': "Ninguém deve ter que se exercitar quando ele/ela está tonto."
    }
}

base_dir = r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\translations'
for lang in ['es', 'fr', 'it', 'pt']:
    po_path = os.path.join(base_dir, lang, 'LC_MESSAGES', 'messages.po')
    if os.path.exists(po_path):
        po = polib.pofile(po_path)
        for entry in po:
            if entry.msgid in tsk_translations and lang in tsk_translations[entry.msgid]:
                entry.msgstr = tsk_translations[entry.msgid][lang]
        po.save()

print("TSK-D Translations Applied.")
