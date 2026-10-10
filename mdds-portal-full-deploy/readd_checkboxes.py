import re

with open('templates/mdds_daily_log.html', 'r', encoding='utf-8') as f:
    content = f.read()

checkbox_html = """
                <!-- Common Symptoms Checklist -->
                <div class="glass-panel p-6 rounded-2xl">
                    <label class="block text-lg font-bold text-white mb-2">{{ _('Which symptoms did you experience today?') }} <span class="text-teal-400 text-sm font-normal ml-2">({{ _('Optional') }})</span></label>
                    <p class="text-gray-400 text-sm mb-4">{{ _('Only check these if you feel it is helpful to track them. Skip if it causes anxiety.') }}</p>
                    
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="symptomsList">
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Rocking" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Rocking (Forward & Backward)') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Swaying" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Swaying (Side to Side)') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Bobbing" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Bobbing (Up & Down)') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Gravitational Pull" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Gravitational Pull / Sinking') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Imbalance" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Imbalance / Unsteadiness') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Brain Fog" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Brain Fog / Cognitive Issues') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Fatigue" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Extreme Fatigue') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Visual Sensitivity" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Visual-Motion Sensitivity') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Ear Fullness" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Ear Fullness / Tinnitus') }}</span>
                        </label>
                        <label class="flex items-center space-x-3 p-3 bg-gray-900/50 border border-gray-700 rounded-lg hover:bg-gray-800 transition cursor-pointer">
                            <input type="checkbox" value="Anxiety" class="symptom-cb form-checkbox h-5 w-5 text-teal-500 rounded bg-gray-900 border-gray-600">
                            <span class="text-gray-300">{{ _('Increased Anxiety / Stress') }}</span>
                        </label>
                    </div>
                </div>
"""

# Insert before "Activities & Timings"
content = content.replace('<!-- Activities & Timings -->', checkbox_html + '\n                <!-- Activities & Timings -->')

# Update the prepareSubmission javascript to collect checkboxes
js_target = """            const date = document.getElementById('logDate').value;
            const notes = document.getElementById('logNotes').value;
            
            const dataPayload = {"""

js_replacement = """            const date = document.getElementById('logDate').value;
            const notes = document.getElementById('logNotes').value;
            
            const selectedSymptoms = Array.from(document.querySelectorAll('.symptom-cb:checked')).map(cb => cb.value);
            
            const dataPayload = {
                symptoms: selectedSymptoms,"""

content = content.replace(js_target, js_replacement)

with open('templates/mdds_daily_log.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added checkboxes back to mdds_daily_log.html")
