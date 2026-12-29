"""Add the existing animation-studio installer without user projects or saves."""
import hashlib
import json
import re
from pathlib import Path

root=Path(__file__).resolve().parent
source=Path('C:/Users/Yan/Desktop/animation-studio/Soft-Frame-Studio-v0.6.exe')
directory=root/'downloads/project-28'
directory.mkdir(exist_ok=True)
parts=[]
digest=hashlib.sha256()
with source.open('rb') as stream:
    while data:=stream.read(48*1024*1024):
        path=directory/f'part-{len(parts)+1:02d}.bin'
        path.write_bytes(data)
        digest.update(data)
        parts.append({'url':path.relative_to(root).as_posix(),'size':len(data)})
verify=hashlib.sha256()
for part in parts:verify.update((root/part['url']).read_bytes())
assert verify.digest()==digest.digest()
total=sum(p.stat().st_size for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts)
assert total<1024**3, total
path=root/'download-manifests.json'
manifest=json.loads(path.read_text(encoding='utf-8'))
manifest['project-28']={'name':'Мягкий кадр / Soft Frame Studio 0.6','filename':source.name,'size':source.stat().st_size,'sha256':digest.hexdigest(),'parts':parts}
path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
path=root/'projects.json'
projects=json.loads(path.read_text(encoding='utf-8'))
project=next(p for p in projects if p['id']=='project-28')
project['description']=[
 'Мягкий кадр / Soft Frame Studio 0.6 от Mango Corparation — локальная Windows-студия рисованной и пластилиновой покадровой анимации с монтажёром.',
 'Версия 0.6: слои рисунка, выделение и трансформация, длительность кадров, автосохранение и звуковая волна в монтажёре. Доступна существующая переносимая Electron-сборка без личных проектов.',
 'Документация описывает экспорт MP4 через включённый FFmpeg. Полная проверка настольного интерфейса и экспорта этой сборки не выполнена. Для 3D-режима нужен WebGL.'
]
url='download.html?id=project-28'
project['links']=[l for l in project['links'] if l['url']!=url]+[{'url':url,'text':'↓ Скачать Windows · EXE · 0.6'}]
project.pop('downloadNotice',None)
path.write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
for name in ['index.html','project-archive.html']:
    path=root/name
    def update(match):
        card=match.group(0)
        if not re.search(r'id=project-28(?:["&])',card) or url in card:return card
        return card.replace('</article>',f'<p><a class="button" href="{url}">↓ Скачать Windows · EXE · 0.6</a></p></article>')
    path.write_text(re.sub(r'<article class="card">.*?</article>',update,path.read_text(encoding='utf-8'),flags=re.S),encoding='utf-8')
print('VERIFIED',source.name,source.stat().st_size,digest.hexdigest())
print('SITE_BYTES',total)
