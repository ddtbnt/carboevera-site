(() => {
  const link = document.querySelector("[data-resume-chapter]");
  if (!link) return;
  try {
    const path = new URL(link.href).pathname;
    const saved = JSON.parse(localStorage.getItem("carboevera.reading.v1") || "{}")[path];
    if (Number.isInteger(saved?.anchor) && saved.anchor > 0) link.hidden = false;
  } catch (_) { /* The primary chapter link works without local storage. */ }
})();
