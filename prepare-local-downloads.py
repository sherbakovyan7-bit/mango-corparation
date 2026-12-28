"""Publish permitted-size existing packages on the same Pages origin."""
import json
import re
import shutil
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / 'downloads'
out.mkdir(exist_ok=True)
temp = Path('C:/Users/Yan/AppData/Local/Temp/opencode')
sources = {
 'project-3': Path('D:/Candy/Candy-Menu.exe'),
 'project-4': Path('D:/ManAdventure/ManAdventure-Online.exe'),
 'project-5': temp/'new-catalog-downloads/BloodyBlocks-Windows.zip',
 'project-7': temp/'six-project-downloads/Mansik.zip',
 'project-8': temp/'six-project-downloads/TimberUSA.zip',
 'project-9': temp/'six-project-downloads/MedPulse.zip',
 'project-10': Path('C:/Users/Yan/Desktop/игра газява/Gazyava-v3.328.exe'),
 'project-13': temp/'mango-lab/VirtualFly.zip',
 'project-14': temp/'mango-lab/Asap.zip',
 'project-15': temp/'mango-lab/SchoolInk.zip',
 'project-18': temp/'new-catalog-downloads/AI-Soyuz.exe',
 'project-20': Path('C:/Users/Yan/Desktop/PiuPiu/verity-desktop/Verity-Desktop-v0.9.5.exe'),
 'project-23': temp/'six-project-downloads/Mechanisms-v0.2.2.exe',
 'project-24': temp/'six-project-downloads/MangoOfficeTycoon.zip',
 'project-25': Path('C:/Users/Yan/Desktop/Auch/release/AUCH-v0.1.4.exe'),
 'project-26': Path('C:/Users/Yan/Desktop/Razvivayka/dist/Razvivayka.exe'),
 'project-27': Path('C:/Users/Yan/Desktop/Monsor/release/Monsor-v0.9.0.zip'),
}
path = root/'projects.json'
projects = json.loads(path.read_text(encoding='utf-8'))
links = {}
for p in projects:
    source = sources.get(p['id'])
    if not source or not source.is_file():
        continue
    dest = out/(source.stem+'.zip')
    if source.suffix.lower()=='.zip':
        shutil.copy2(source,dest)
    else:
        with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            z.write(source,source.name)
    if dest.stat().st_size >= 95*1024*1024:
        dest.unlink()
        print('Too large:',p['name'])
        continue
    url='downloads/'+dest.name
    p['links'].append({'url':url,'text':'↓ Скачать Windows · ZIP'})
    p.pop('downloadNotice',None)
    links[p['id']]=url
    print('READY',p['id'],dest.name,dest.stat().st_size)
assert sum(f.stat().st_size for f in out.iterdir())<800*1024*1024
path.write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
for filename in ['index.html','project-archive.html']:
    file=root/filename
    text=file.read_text(encoding='utf-8')
    def update(match):
        card=match.group(0)
        ids=re.findall(r'id=(project-\d+)',card)
        if not ids or ids[0] not in links:
            return card
        card=re.sub(r'<span class="small">Скачивание временно недоступно:.*?</span>','',card)
        return card.replace('</article>',f'<p><a class="button" download href="{links[ids[0]]}">↓ Скачать Windows · ZIP</a></p></article>')
    text=re.sub(r'<article class="card">.*?</article>',update,text,flags=re.S)
    file.write_text(text,encoding='utf-8')
print('TOTAL',len(links),'downloads')
