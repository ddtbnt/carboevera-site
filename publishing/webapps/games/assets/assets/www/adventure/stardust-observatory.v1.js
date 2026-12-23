/* A separate no-score training stop. Does not hook the main game's inputs or saves. */
(() => {
  "use strict";
  const panel = document.querySelector("#ce-stardust-observatory");
  if (!panel) return;
  // Keep native Space/Enter behavior; the canvas engine listens on document.
  panel.addEventListener("keydown", event => event.stopPropagation());
  panel.addEventListener("keyup", event => event.stopPropagation());
  const start = panel.querySelector("[data-start]");
  const routes = panel.querySelector("[data-routes]");
  const feedback = panel.querySelector("[data-feedback]");
  const fact = panel.querySelector("[data-fact]");
  const source = panel.querySelector("[data-source]");
  const lanes = Array.from(routes.querySelectorAll("button"));
  let round = 0;
  let active = false;
  const order = ["swift-tde-2025abcr", "rubin-2025-mn45"];

  async function load() {
    start.disabled = true;
    feedback.textContent = "Đang tải thẻ quan sát…";
    try {
      const response = await fetch("/adventure/astronomy-catalog.v1.json");
      if (!response.ok) throw Error("Catalog request failed");
      const catalog = await response.json();
      if (catalog.schemaVersion !== 1 || order.some(id => !catalog.records[id])) throw Error("Invalid catalog");
      return catalog;
    } catch {
      feedback.textContent = "Chưa mở được kho thiên thể. Bạn vẫn có thể chơi ở phía trên.";
      start.disabled = false;
      return null;
    }
  }
  let data;
  start.hidden = false;
  start.addEventListener("click", async () => {
    data ||= await load();
    if (!data) return;
    start.disabled = false;
    const id = order[round % order.length];
    const record = data.records[id];
    const citation = data.sources[record.sourceIds[0]];
    const hazard = round % 4 < 2 ? round % 2 : 1 - (round % 2);
    panel.dataset.hazard = String(hazard);
    for (const [index, lane] of lanes.entries()) {
      lane.querySelector("[data-cue]").textContent = index !== hazard ? "Trống" :
        (id === order[0] ? "Dải vật chất ▨" : "Tiểu hành tinh ◈");
      lane.dataset.blocked = String(index === hazard);
      lane.disabled = false;
    }
    feedback.textContent = "Màn quan sát: " + record.name.vi + ". Chọn lối đang trống.";
    fact.textContent = record.fact.vi;
    fact.hidden = true;
    source.href = citation.url;
    source.textContent = "Nguồn: " + citation.publisher;
    source.hidden = true;
    active = true;
    routes.hidden = false;
    start.hidden = true;
    lanes[0].focus();
  });
  for (const [index, lane] of lanes.entries()) {
    lane.addEventListener("click", () => {
      if (!active) return;
      if (index === Number(panel.dataset.hazard)) {
        feedback.textContent = "Lối này có vật cản. Nhìn lại tín hiệu và thử lối kia; không mất điểm.";
        return;
      }
      active = false;
      round += 1;
      feedback.textContent = "Carbo qua an toàn!";
      fact.hidden = false;
      source.hidden = false;
      start.textContent = "Thử trường quan sát tiếp theo";
      start.hidden = false;
      start.focus();
      for (const option of lanes) option.disabled = true;
    });
  }
})();
