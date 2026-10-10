import re

with open('templates/assign.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Insert the Fast-Track toggle below the forms list
toggle_html = """
                <div class="mt-4 pt-4 border-t border-gray-200">
                    <label class="flex items-center space-x-3 cursor-pointer bg-blue-50 p-3 rounded-lg border border-blue-200 hover:bg-blue-100 transition">
                        <input type="checkbox" id="fastTrack" class="form-checkbox h-5 w-5 text-blue-600 rounded">
                        <div>
                            <span class="text-blue-900 font-bold block">Fast-Track (Bypass Intake/Demographics)</span>
                            <span class="text-blue-700 text-xs">For returning clients logging daily. Jumps straight to the form.</span>
                        </div>
                    </label>
                </div>
"""
content = content.replace('</div>\n                \n                <div id="errorMessage"', toggle_html + '</div>\n                \n                <div id="errorMessage"')

# Update the javascript payload
js_target = """            const payload = {
                client_id: clientId,
                client_email: clientEmail,
                personal_note: personalNote,
                forms: selectedForms,
                base_url: baseUrl
            };"""

js_replacement = """            
            const fastTrack = document.getElementById('fastTrack').checked;
            if (fastTrack) {
                selectedForms.unshift('bypass_demo');
            }
            
            const payload = {
                client_id: clientId,
                client_email: clientEmail,
                personal_note: personalNote,
                forms: selectedForms,
                base_url: baseUrl
            };"""

content = content.replace(js_target, js_replacement)

with open('templates/assign.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("assign.html updated with Fast-Track toggle.")
