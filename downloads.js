"use strict";
document.addEventListener("click", event => {
  const link = event.target.closest("a");
  if (!link) return;
  const url = new URL(link.href, location.href);
  if (url.hostname === "github.com" && url.pathname.includes("/releases/download/")) {
    link.target = "_blank";
    link.rel = "noopener noreferrer";
  }
});
