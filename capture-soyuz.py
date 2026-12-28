import os
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parent
profile=tempfile.mkdtemp(prefix='soyuz-capture-',dir='C:/Users/Yan/AppData/Local/Temp/opencode')
env=dict(os.environ,APPDATA=profile,LOCALAPPDATA=profile)
exe=next(Path('C:/Users/Yan/Desktop/AISoyuz/dist').glob('*.exe'))
process=subprocess.Popen([str(exe),'--no-ui','--port','18769'],env=env)
try:
    for attempt in range(90):
        try:
            urllib.request.urlopen('http://127.0.0.1:18769/',timeout=1).close()
            break
        except Exception:
            time.sleep(0.5)
    with sync_playwright() as p:
        browser=p.chromium.launch(args=['--mute-audio'])
        page=browser.new_page(viewport={'width':1280,'height':860})
        page.goto('http://127.0.0.1:18769/',wait_until='networkidle')
        page.screenshot(path=str(root/'images/ai-soyuz-interface.png'))
        browser.close()
finally:
    subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True)
