"use strict";
async function showProject() {
  try {
    const response = await fetch("projects.json?v=local-downloads-1", { cache: "no-store" });
    if (!response.ok) throw new Error("Каталог временно недоступен.");
    const projects = await response.json();
    const id = new URLSearchParams(location.search).get("id");
    const project = projects.find(p => p.id === id);
    if (!project) throw new Error("Проект не найден. Вернитесь в каталог.");
    document.title = `${project.name} — Mango Corparation`;
    document.getElementById("name").textContent = project.name;
    for (const text of project.description) {
      const paragraph = document.createElement("p");
      paragraph.textContent = text;
      document.getElementById("description").append(paragraph);
    }
    for (const link of project.links) {
      const destination = new URL(link.url, location.href);
      if (destination.hostname === "github.com" || destination.hostname.endsWith(".github.com")) continue;
      const a = document.createElement("a");
      a.href = link.url;
      if (link.url.startsWith("downloads/")) a.download = "";
      a.textContent = link.text;
      a.className = "button";
      document.getElementById("actions").append(a);
    }
    if (project.downloadNotice) {
      const notice = document.createElement("p");
      notice.textContent = project.downloadNotice;
      document.getElementById("actions").append(notice);
    }
    if (project.article) {
      const heading = document.createElement("h2");
      heading.textContent = project.article.title;
      const container = document.getElementById("description");
      container.append(heading);
      for (const text of project.article.paragraphs) {
        const paragraph = document.createElement("p");
        paragraph.textContent = text;
        container.append(paragraph);
      }
    }
    for (const image of project.images) {
      const figure = document.createElement("figure");
      const a = document.createElement("a");
      a.href = image.src;
      const img = document.createElement("img");
      img.src = image.src;
      img.alt = image.caption;
      img.loading = "lazy";
      a.append(img);
      const caption = document.createElement("figcaption");
      caption.textContent = image.caption;
      figure.append(a, caption);
      document.getElementById("gallery").append(figure);
    }
    document.getElementById("image-note").textContent = project.images.length
      ? "Изображения этого проекта. Полный размер доступен по нажатию."
      : "Настоящие скриншоты этого проекта пока не добавлены. Изображения других игр и выдуманные кадры не используются.";
    for (const other of projects.filter(p => p.id !== id).slice(0, 8)) {
      const a = document.createElement("a");
      a.href = `project.html?id=${encodeURIComponent(other.id)}`;
      a.textContent = other.name;
      document.getElementById("related").append(a);
    }
  } catch (error) {
    document.getElementById("name").textContent = "Страница проекта";
    document.getElementById("error").textContent = error.message;
  }
}
showProject();
