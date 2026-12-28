"""Store existing public installers as same-origin chunks; verify exact bytes."""
import hashlib
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
sources = {
    'project-2': Path('C:/Users/Yan/Desktop/PiuPiu/after-closing/After-Closing-v0.42.0.exe'),
    'project-20': Path('C:/Users/Yan/Desktop/PiuPiu/verity-desktop/Verity-Desktop-v0.9.5.exe'),
    'project-23': Path('C:/Users/Yan/AppData/Local/Temp/opencode/six-project-downloads/Mechanisms-v0.2.2.exe'),
    'project-25': Path('C:/Users/Yan/Desktop/Auch/release/AUCH-v0.1.4.exe'),
}
projects = json.loads((root/'projects.json').read_text(encoding='utf-8'))
manifests = {}
for project in projects:
    source = sources.get(project['id'])
    if source is None:
        continue
    directory = root/'downloads'/project['id']
    directory.mkdir(exist_ok=True)
    parts = []
    original = hashlib.sha256()
    with source.open('rb') as stream:
        while data := stream.read(48 * 1024 * 1024):
            part = directory/f'part-{len(parts)+1:02d}.bin'
            part.write_bytes(data)
            original.update(data)
            parts.append({'url': part.relative_to(root).as_posix(), 'size': len(data)})
    combined = hashlib.sha256()
    for part in parts:
        combined.update((root/part['url']).read_bytes())
    assert combined.digest() == original.digest()
    manifests[project['id']] = {'name': project['name'], 'filename': source.name,
        'size': source.stat().st_size, 'sha256': original.hexdigest(), 'parts': parts}
    url = f'download.html?id={project["id"]}'
    project['links'] = [link for link in project['links'] if not link['url'].startswith('download.html?')]
    project['links'].append({'url': url, 'text': '↓ Скачать Windows · EXE'})
    project.pop('downloadNotice', None)
    print('VERIFIED', source.name, source.stat().st_size)
total = sum(p.stat().st_size for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts)
assert total < 1000 * 1024 * 1024, total
(root/'projects.json').write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'download-manifests.json').write_text(json.dumps(manifests,ensure_ascii=False,indent=2),encoding='utf-8')
for filename in ['index.html', 'project-archive.html']:
    path = root/filename
    def update(match):
        card = match.group(0)
        ids = re.findall(r'id=(project-\d+)',card)
        if not ids or ids[0] not in manifests:
            return card
        card = re.sub(r'<span class="small">Скачивание временно недоступно:.*?</span>', '', card)
        return card.replace('</article>', f'<p><a class="button" href="download.html?id={ids[0]}">↓ Скачать Windows · EXE</a></p></article>')
    path.write_text(re.sub(r'<article class="card">.*?</article>',update,path.read_text(encoding='utf-8'),flags=re.S),encoding='utf-8')
print('Site size:',total)
