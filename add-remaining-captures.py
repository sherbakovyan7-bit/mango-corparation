import json
from pathlib import Path

root=Path(__file__).resolve().parent
path=root/'projects.json'
projects=json.loads(path.read_text(encoding='utf-8'))
shots={
 'project-10':('gazyava.png','Gazyava 3.328 — настоящее главное меню EXE с чистым профилем, без личных миров.'),
 'project-13':('virtualfly.png','VirtualFly — кадр настоящей модели NeuroMechFly, отрисованный MuJoCo из локального проекта; не модель мозга.'),
 'project-18':('ai-soyuz-interface.png','ИИ-Союз — интерфейс существующей EXE-сборки с чистым профилем и демонстрационными участниками, без личных чатов.'),
 'project-21':('device-market.png','Device Market — интерфейс локального Godot-прототипа 0.1; не подтверждение удалённого подключения.'),
 'project-24':('office-tycoon.png','Mango Office Tycoon — настоящий стартовый экран EXE, запущенного без личного сохранения.'),
 'project-26':('razvivayka.png','Развивайка — главное меню Windows-сборки с чистым профилем.'),
 'project-33':('russianpython.png','Русский Питон — настоящее окно редактора со стартовым примером.'),
 'project-36':('project-36-interface.png','Помоги семьям — локальный предпросмотр настоящих шаблонов проекта с пустыми данными. Не действующий публичный сервис.'),
}
for p in projects:
 if p['id'] in shots:
  filename,caption=shots[p['id']]
  assert (root/'images'/filename).is_file()
  p['images']=[{'src':'images/'+filename,'caption':caption}]
path.write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
print('Added',len(shots),'real captures')
