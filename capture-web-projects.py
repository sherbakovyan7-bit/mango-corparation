"""Capture real local interfaces in a clean, silent, disposable browser context."""
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
DESKTOP = Path('C:/Users/Yan/Desktop')
items = {
 'project-36': ('C:/Users/Yan/AppData/Local/Temp/opencode/pomogi-screenshot-source', 'index.html'),
 'project-6': ('PiuPiu/babyhotline', 'index.html'),
 'project-19': ('D:/MyGos', 'index.html'),
 'project-20': ('PiuPiu/verity-desktop/dist', 'index.html'),
 'project-23': ('PiuPiu/mechanisms/dist', 'index.html'),
 'project-25': ('Auch/dist', 'index.html'),
 'project-28': ('animation-studio/dist', 'index.html'),
 'project-29': ('Clinic/dist', 'index.html'),
 'project-30': ('EkonomRadar', 'EkonomRadar.html'),
 'project-35': ('TABLEGAMES2D', 'index.html'),
}
projects = json.loads((ROOT/'projects.json').read_text(encoding='utf-8'))
import sys
if len(sys.argv)>1:
    items={key:value for key,value in items.items() if key in sys.argv[1:]}
with sync_playwright() as p:
    browser = p.chromium.launch(args=['--mute-audio'])
    for id, (folder, filename) in items.items():
        directory = Path(folder)
        if not directory.is_absolute(): directory = DESKTOP/directory
        if not (directory/filename).is_file():
            print('MISSING', id, flush=True)
            continue
        handler = functools.partial(SimpleHTTPRequestHandler,directory=str(directory))
        server = ThreadingHTTPServer(('127.0.0.1',0),handler)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        context = browser.new_context(viewport={'width':1280,'height':800})
        context.route('**/*',lambda route: route.abort() if route.request.resource_type=='media' else route.continue_())
        page = context.new_page()
        try:
            page.goto(f'http://127.0.0.1:{server.server_port}/{filename}',wait_until='networkidle',timeout=25000)
            page.screenshot(path=str(ROOT/'images'/f'{id}-interface.png'))
            project = next(x for x in projects if x['id']==id)
            project['images'] = [{'src':f'images/{id}-interface.png','caption':project['name']+' — локальный веб-интерфейс из исходного проекта; не проверка серверных функций.'}]
            print('CAPTURED',id, page.title(),flush=True)
        except Exception as e: print('FAILED',id,str(e),flush=True)
        finally:
            context.close()
            server.shutdown()
    browser.close()
(ROOT/'projects.json').write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
