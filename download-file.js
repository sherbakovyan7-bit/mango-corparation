"use strict";
(async () => {
  const status = document.getElementById("status");
  const start = document.getElementById("start");
  const save = document.getElementById("save");
  let objectURL;
  try {
    const response = await fetch("download-manifests.json", { cache: "no-store" });
    if (!response.ok) throw new Error("Не удалось получить список файлов.");
    const files = await response.json();
    const file = files[new URLSearchParams(location.search).get("id")];
    if (!file) throw new Error("Файл не найден.");
    document.getElementById("name").textContent = file.name;
    status.textContent = `Размер: ${(file.size / 1048576).toFixed(1)} МБ. Нажмите «Скачать EXE».`;
    start.disabled = false;
    start.addEventListener("click", async () => {
      start.disabled = true;
      save.hidden = true;
      if (objectURL) URL.revokeObjectURL(objectURL);
      try {
        const chunks = [];
        let loaded = 0;
        for (const part of file.parts) {
          const url = new URL(part.url, location.href);
          if (url.origin !== location.origin) throw new Error("Недопустимый адрес файла.");
          status.textContent = `Загрузка: ${Math.round(loaded / file.size * 100)}%`;
          const r = await fetch(url);
          if (!r.ok) throw new Error(`Ошибка загрузки: ${r.status}. Попробуйте позже.`);
          const blob = await r.blob();
          if (blob.size !== part.size) throw new Error("Часть файла загружена не полностью.");
          chunks.push(blob);
          loaded += blob.size;
        }
        if (loaded !== file.size) throw new Error("Размер файла не совпадает.");
        const blob = new Blob(chunks, { type: "application/octet-stream" });
        objectURL = URL.createObjectURL(blob);
        save.href = objectURL;
        save.download = file.filename;
        save.hidden = false;
        save.click();
        status.textContent = "Файл готов. Если сохранение не началось, нажмите «Сохранить EXE».";
      } catch (error) {
        status.textContent = error.message;
      } finally {
        start.disabled = false;
      }
    });
  } catch (error) {
    status.textContent = error.message;
  }
})();
