"""Verify rebuilt EXE in a clean profile and replace its same-origin download."""
import hashlib
import json
import os
import subprocess
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

root=Path(__file__).resolve().parent
exe=next(Path('C:/Users/Yan/AppData/Local/Temp/opencode/soyuz-update/dist').glob('*.exe'))
profile=tempfile.mkdtemp(prefix='soyuz-build-test-',dir='C:/Users/Yan/AppData/Local/Temp/opencode')
process=subprocess.Popen([str(exe),'--no-ui','--port','18779'],env=dict(os.environ,APPDATA=profile,LOCALAPPDATA=profile))
try:
    for attempt in range(120):
        try:
            with urllib.request.urlopen('http://127.0.0.1:18779/api/state',timeout=1) as response:
                state=json.load(response)
            break
        except Exception:
            time.sleep(.5)
    else: raise RuntimeError('Built EXE did not start')
    assert 'images' in state and 'participants' in state
    with urllib.request.urlopen('http://127.0.0.1:18779/',timeout=5) as response:
        assert response.status==200
        assert b'btnShutdown' not in response.read()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(args=['--mute-audio'])
        page=browser.new_page(viewport={'width':1280,'height':860})
        page.goto('http://127.0.0.1:18779/',wait_until='networkidle')
        assert page.locator('#btnShutdown').count()==0
        page.screenshot(path=str(root/'images/ai-soyuz-interface.png'))
        browser.close()
    print('BUILT_EXE_TEST_OK root state images')
finally:
    subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True)
dest=root/'downloads/AI-Soyuz.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
    archive.write(exe,'AI-Soyuz.exe')
with zipfile.ZipFile(dest) as archive:
    assert hashlib.sha256(archive.read('AI-Soyuz.exe')).digest()==hashlib.sha256(exe.read_bytes()).digest()
assert dest.stat().st_size<95*1024*1024
path=root/'projects.json'
projects=json.loads(path.read_text(encoding='utf-8'))
project=next(p for p in projects if p['id']=='project-18')
for image in project['images']:
    if image['src'].startswith('images/ai-soyuz-interface.png'):
        image['src']='images/ai-soyuz-interface.png?v=20261229-no-close'
project['description']=[
 'ИИ-Союз от Mango Corparation — обсуждения между настраиваемыми ИИ-участниками. Обновлённая Windows-сборка из исходников от 29 декабря 2026 года.',
 'Добавлена очередь запросов и интеграция локальной генерации изображений. Для изображений отдельно нужны ImageGen/generate.py, Python и зависимости генератора: они не включены в EXE. Внешние ИИ-провайдеры требуют настройки и могут быть платными.',
 'Проверены запуск готового EXE в чистом профиле, выдача интерфейса и API состояния. Внешние провайдеры и фактическая генерация изображений не проверялись. Личные ключи и чаты в архив не включены.'
]
for link in project['links']:
    if link['url'].startswith('downloads/AI-Soyuz.zip'):
        link['url']='downloads/AI-Soyuz.zip?v=20261229-no-close'
        link['text']='↓ Скачать Windows · ZIP · 29.12.2026'
path.write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
for name in ['index.html','project-archive.html']:
    path=root/name
    text=path.read_text(encoding='utf-8').replace('href="downloads/AI-Soyuz.zip"','href="downloads/AI-Soyuz.zip?v=20261229-no-close"').replace('href="downloads/AI-Soyuz.zip?v=20261229"','href="downloads/AI-Soyuz.zip?v=20261229-no-close"')
    path.write_text(text,encoding='utf-8')
print('PACKAGE_VERIFIED',dest.stat().st_size,hashlib.sha256(exe.read_bytes()).hexdigest())
