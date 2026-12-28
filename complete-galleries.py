"""Attach verified captures; use clearly labelled text covers for unavailable projects."""
import html
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
path = root/'projects.json'
projects = json.loads(path.read_text(encoding='utf-8'))
shots = {
 'project-10': ('gazyava.png','Gazyava — окно существующей Windows-сборки.'),
 'project-14': ('asap-controls.png','Asap Lite 0.6 — панель управления; переписка не публикуется.'),
 'project-15': ('schoolink.png','SchoolInk — настоящее окно задания на рукописный ответ.'),
 'project-17': ('emulator68.png','Emulator68 — окно оболочки; не подтверждение работы сторонних движков.'),
 'project-27': ('monsor.png','Monsor — настоящий кадр из локального Godot-проекта.'),
 'project-32': ('wrong-frame.png','«Не тот кадр» — настоящий кадр из локального Godot-проекта.'),
 'project-33': ('russianpython.png','Русский Питон — окно найденного редактора.'),
 'project-34': ('shaurma333.png','Shaurma333 — настоящий кадр из локального Godot-проекта.'),
}
source = root/'images/asap.png'
if source.is_file():
    with Image.open(source) as image:
        image.crop((0,0,image.width,min(330,image.height))).save(root/'images/asap-controls.png')
for project in projects:
    if project['id'] in shots:
        filename, caption = shots[project['id']]
        if (root/'images'/filename).is_file():
            project['images'] = [{'src':'images/'+filename,'caption':caption}]
    if not project['images']:
        filename = 'images/'+project['id']+'-cover.svg'
        name = project['name']
        # Pure text editorial cover, never a fabricated game scene.
        words=name.split()
        lines=['']
        for word in words:
            if len(lines[-1])+len(word)>30: lines.append(word)
            else: lines[-1]+=(' ' if lines[-1] else '')+word
        title=''.join(f'<text x="64" y="{220+i*64}" font-size="44" fill="#fff">{html.escape(line)}</text>' for i,line in enumerate(lines))
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720"><rect width="1280" height="720" fill="#122333"/><rect x="64" y="100" width="100" height="8" fill="#ffc36e"/><g font-family="sans-serif"><text x="64" y="80" font-size="23" fill="#ffc36e">MANGO CORPARATION · КАТАЛОГ</text>{title}<text x="64" y="560" font-size="28" fill="#ffc36e">Информационная обложка — не скриншот</text><text x="64" y="620" font-size="24" fill="#c1cbd5">Кадр работающего приложения пока не получен.</text></g></svg>'
        (root/filename).write_text(svg,encoding='utf-8')
        project['images']=[{'src':filename,'caption':name+' — текстовая обложка каталога, не изображение интерфейса или игрового процесса.'}]
        print('COVER',project['id'])
    for image in project['images']:
        assert (root/image['src']).is_file()
path.write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
print('GALLERIES',sum(bool(p['images']) for p in projects),'/',len(projects))
