import os, re

src = r'C:\Users\being\.gemini\antigravity\scratch\ctsib-balance-app\index.html'
dest = r'C:\Users\being\.gemini\antigravity\scratch\mdds-portal\templates\ctsib.html'

with open(src, 'r', encoding='utf-8') as f:
    html = f.read()

new_sync = '''function syncDatabase(res){
  const payload = {
    client: S.client,
    setup: S.setup,
    results: res,
    date: new Date().toISOString()
  };
  
  fetch('/form/ctsib', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
  .then(response => {
     if(response.ok) {
         console.log('Synced to portal successfully');
     }
  })
  .catch(error => console.error('DB Sync Error:', error));
}'''

html = re.sub(r'function syncDatabase\(res\)\{.*?\n\}', new_sync, html, flags=re.DOTALL)

init_script = '''
window.addEventListener('load',()=>{
    const urlParams = new URLSearchParams(window.location.search);
    const cId = urlParams.get('client_id');
    if(cId) {
        document.getElementById('p-code').value = cId;
    } else {
        genCode();
    }
});
'''
html = html.replace("window.addEventListener('load',()=>{genCode();});", init_script)

with open(dest, 'w', encoding='utf-8') as f:
    f.write(html)

print('Copied and modified ctsib.html')
