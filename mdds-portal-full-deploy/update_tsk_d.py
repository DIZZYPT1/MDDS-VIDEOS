import re

with open('templates/tsk_d.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace header text
content = content.replace('>Tampa Scale for Kinesiophobia<', '>{{ _("Tampa Scale for Kinesiophobia") }}<')
content = content.replace('>Modified for Dizziness (TSK-D)<', '>{{ _("Modified for Dizziness (TSK-D)") }}<')
content = content.replace('>Please rate the following statements based on your current experience with dizziness and imbalance by selecting the answer that best describes your feelings.<', '>{{ _("Please rate the following statements based on your current experience with dizziness and imbalance by selecting the answer that best describes your feelings.") }}<')
content = content.replace('Submit Questionnaire', '{{ _("Submit Questionnaire") }}')
content = content.replace('>Strongly Disagree<', '>{{ _("Strongly Disagree") }}<')
content = content.replace('>Disagree<', '>{{ _("Disagree") }}<')
content = content.replace('>Agree<', '>{{ _("Agree") }}<')
content = content.replace('>Strongly Agree<', '>{{ _("Strongly Agree") }}<')

# Replace python list of questions with gettext wrapped text
questions = [
    "I am afraid that I might injure myself if I exercise.",
    "If I were to try to overcome it, my dizziness would increase.",
    "My body is telling me I have something dangerously wrong.",
    "My dizziness would probably be relieved if I were to exercise.",
    "People are not taking my medical condition seriously enough.",
    "My accident has put my body at risk for the rest of my life.",
    "Dizziness always means I have injured my body.",
    "Just because something aggravates my dizziness does not mean it is dangerous.",
    "I am afraid that I might injure myself accidentally.",
    "Simply being careful that I do not make any unnecessary movements is the safest thing I can do to prevent my dizziness from worsening.",
    "I would not have this much dizziness if there were not something potentially dangerous going on in my body.",
    "Although my condition is dizzying, I would be better off if I were physically active.",
    "Dizziness lets me know when to stop exercising so that I do not injure myself.",
    "It is really not safe for a person with a condition like mine to be physically active.",
    "I cannot do all the things normal people do because it is too easy for me to get injured.",
    "Even though something is causing me a lot of dizziness, I do not think it is actually dangerous.",
    "No one should have to exercise when he/she is dizzy."
]

for q in questions:
    content = content.replace(f'"{q}"', f'_("{q}")')

with open('templates/tsk_d.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("tsk_d.html updated.")
