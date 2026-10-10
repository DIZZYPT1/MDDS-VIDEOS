import glob

lang_selector = """
<div class="fixed top-4 right-4 z-50">
    <select onchange="const url = new URL(window.location.href); url.searchParams.set('lang', this.value); window.location.href = url.href;" class="bg-white border border-gray-300 text-gray-700 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block p-2 shadow-sm">
        <option value="en" {% if lang == 'en' %}selected{% endif %}>🇺🇸 English</option>
        <option value="es" {% if lang == 'es' %}selected{% endif %}>🇪🇸 Español</option>
        <option value="fr" {% if lang == 'fr' %}selected{% endif %}>🇫🇷 Français</option>
        <option value="it" {% if lang == 'it' %}selected{% endif %}>🇮🇹 Italiano</option>
        <option value="pt" {% if lang == 'pt' %}selected{% endif %}>🇵🇹 Português</option>
    </select>
</div>
"""

for f in glob.glob(r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\templates\*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'fixed top-4 right-4 z-50' not in content:
        content = content.replace('<body class="', lang_selector + '\n<body class="')
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
