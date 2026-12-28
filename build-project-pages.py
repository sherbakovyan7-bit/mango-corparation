"""Build a static project catalog from the existing curated cards. No network access."""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
projects = []
by_name = {}
def plain(value):
    return html.unescape(re.sub(r'<[^>]+>', '', value)).strip()

for filename in ['index.html', 'project-archive.html']:
    path = ROOT / filename
    source = path.read_text(encoding='utf-8')
    def convert(match):
        card = match.group(0)
        heading = re.search(r'<h[23]>(.*?)</h[23]>', card, re.S)
        if not heading:
            return card
        name = plain(heading[1])
        project = by_name.get(name)
        if project is None:
            project = {'id': f'project-{len(projects)+1}', 'name': name,
                       'description': [plain(p) for p in re.findall(r'<p\b[^>]*>(.*?)</p>', card, re.S)],
                       'links': [], 'images': []}
            for url, text in re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', card, re.S):
                label = plain(text)
                if 'Сайт игры' in label or 'Подробнее в каталоге' in label:
                    continue
                if url.startswith(('https://', 'http://')) or url.endswith('.md'):
                    project['links'].append({'url': html.unescape(url), 'text': label})
            projects.append(project)
            by_name[name] = project
        href = f'project.html?id={project["id"]}'
        card = card[:heading.start()] + f'<h3><a href="{href}">{html.escape(name)}</a></h3>' + card[heading.end():]
        card = re.sub(r'<a\b[^>]*href="[^"]+"[^>]*>Сайт игры →</a>', '', card)
        return card.replace('</article>', f'<p><a class="button" href="{href}">О проекте и скриншоты →</a></p></article>')
    parts = source.split('<section class="section" id="articles">', 1)
    parts[0] = re.sub(r'<article class="card">.*?</article>', convert, parts[0], flags=re.S)
    source = '<section class="section" id="articles">'.join(parts)
    path.write_text(source, encoding='utf-8')

images = {
    'Piu Piu / SECTOR07': [('sector07/screenshot.png', 'Архивный кадр SECTOR07 2.86 — поезд; не версия 3.62-fix')],
    'После закрытия': [('after-closing/screenshot.png', 'Кадр из «После закрытия» 0.42.0 — Meridian')],
    'Man Adventure': [('man-adventure/solo.png', 'Одиночная игра'), ('man-adventure/server.png', 'Хост с подключённым игроком — тест на одном ПК'), ('man-adventure/level-18.png', 'Уровень 18')],
    'Candy': [('D:/CandySite/screenshot.png', 'Продавец и конфеты'), ('D:/CandySite/screenshot-shop.png', 'Магазин Candy'), ('D:/CandySite/screenshot-cups.png', 'Выбор стаканчика')],
    'ИИ-Союз': [('C:/Users/Yan/Desktop/AISoyuz/icon.png', 'Иконка приложения ИИ-Союз — не скриншот интерфейса')],
    'MedPulse': [('D:/MedicGame/preview.png', 'Существующий предпросмотр MedPulse; соответствие версии v4 не подтверждено')],
}
(ROOT / 'images').mkdir(exist_ok=True)
for name, items in images.items():
    if name not in by_name:
        continue
    for i, (source, caption) in enumerate(items):
        source = Path(source)
        if not source.is_absolute():
            source = ROOT.parent / source
        if source.is_file():
            dest = f'images/{by_name[name]["id"]}-{i}.png'
            shutil.copy2(source, ROOT / dest)
            by_name[name]['images'].append({'src': dest, 'caption': caption})
(ROOT / 'projects.json').write_text(json.dumps(projects, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'Built {len(projects)} project pages, {sum(len(p["images"]) for p in projects)} images')
