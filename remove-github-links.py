"""Remove GitHub destinations rather than masking or redirecting them."""
import json
import re
from pathlib import Path
from urllib.parse import urlparse

root = Path(__file__).resolve().parent
def github(url):
    host = (urlparse(url).hostname or '').lower()
    return host == 'github.com' or host.endswith('.github.com')

removed = 0
for path in root.glob('*.html'):
    text = path.read_text(encoding='utf-8')
    def replace(match):
        global removed
        tag = match.group(0)
        href = re.search(r'href="([^"]+)"', tag)
        if not href or not github(href[1]):
            return tag
        removed += 1
        if '/releases/download/' in href[1]:
            return '<span class="small">Скачивание временно недоступно: ожидается перенос файлов с GitHub.</span>'
        return ''
    text = re.sub(r'<a\b[^>]*>.*?</a>', replace, text, flags=re.S)
    path.write_text(text, encoding='utf-8')

path = root / 'projects.json'
projects = json.loads(path.read_text(encoding='utf-8'))
for project in projects:
    unavailable = any(github(link['url']) and '/releases/download/' in link['url'] for link in project['links'])
    project['links'] = [link for link in project['links'] if not github(link['url'])]
    if unavailable:
        project['downloadNotice'] = 'Скачивание временно недоступно: файлы ещё не перенесены с GitHub на другое хранилище.'
path.write_text(json.dumps(projects, ensure_ascii=False, indent=2), encoding='utf-8')
print('Removed GitHub links:', removed)
