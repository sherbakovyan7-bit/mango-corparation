"use strict";
// Guard against stale links left in a cached document. Never open GitHub.
document.addEventListener("click", event => {
  const link = event.target.closest("a");
  if (!link) return;
  const url = new URL(link.href, location.href);
  if (url.hostname === "github.com" || url.hostname.endsWith(".github.com")) {
    event.preventDefault();
    window.alert("Эта ссылка отключена. Скачивание временно недоступно до переноса файлов.");
  }
}, true);
