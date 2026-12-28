"""Keep project browsing local; allow direct file downloads and author profile."""
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
PROFILE = 'https://github.com/sherbakovyan7-bit'

def allowed(url):
    parsed = urlparse(url)
    if parsed.hostname != 'github.com':
        return True
    return url.rstrip('/') == PROFILE or '/releases/download/' in parsed.path

for path in ROOT.glob('*.html'):
    text = path.read_text(encoding='utf-8')
    def clean(match):
        tag = match.group(0)
        href = re.search(r'href="([^"]+)"', tag)
        return tag if not href or allowed(href[1]) else ''
    text = re.sub(r'<a\b[^>]*>.*?</a>', clean, text, flags=re.S)
    path.write_text(text, encoding='utf-8')

path = ROOT / 'projects.json'
projects = json.loads(path.read_text(encoding='utf-8'))
for project in projects:
    project['links'] = [link for link in project['links'] if allowed(link['url'])]
path.write_text(json.dumps(projects, ensure_ascii=False, indent=2), encoding='utf-8')
print('Project browsing links cleaned; direct downloads and author profile preserved.')
