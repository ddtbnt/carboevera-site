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
  const lang = (document.querySelector("#ceGame") || {}).dataset?.lang || document.documentElement.lang || "en";
  const T = {
    vi: {loading:T.loading,fail:T.fail,empty:T.empty,stream:T.stream,asteroid:T.asteroid,scene:"Màn quan sát: ",choose:". Chọn lối đang trống.",source:T.source,blocked:T.blocked,safe:T.safe,next:T.next},
    en: {loading:"Loading observation cards…",fail:"The astronomy catalog could not be opened. You can still play above.",empty:"Clear",stream:"Matter stream ▨",asteroid:"Asteroid ◈",scene:"Observation scene: ",choose:". Choose the clear path.",source:"Source: ",blocked:"This path is blocked. Look at the signs again and try the other path; no points lost.",safe:"Carbo made it through safely!",next:"Try the next observation field"},
    fr: {loading:"Chargement des cartes d’observation…",fail:"Le catalogue astronomique n’a pas pu s’ouvrir. Tu peux toujours jouer ci-dessus.",empty:"Libre",stream:"Ruban de matière ▨",asteroid:"Astéroïde ◈",scene:"Scène d’observation : ",choose:". Choisis le passage libre.",source:"Source : ",blocked:"Ce passage est bloqué. Regarde encore les signes et essaie l’autre passage ; aucun point perdu.",safe:"Carbo est passé en sécurité !",next:"Essayer le champ d’observation suivant"}
  }[lang] || {};
  const lanes = Array.from(routes.querySelectorAll("button"));
  let round = 0;
  let active = false;
  const order = ["swift-tde-2025abcr", "rubin-2025-mn45"];

  async function load() {
    start.disabled = true;
    feedback.textContent = T.loading;
    try {
      const response = await fetch("/adventure/astronomy-catalog.v1.json");
      if (!response.ok) throw Error("Catalog request failed");
      const catalog = await response.json();
      if (catalog.schemaVersion !== 1 || order.some(id => !catalog.records[id])) throw Error("Invalid catalog");
      return catalog;
    } catch {
      feedback.textContent = T.fail;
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
      lane.querySelector("[data-cue]").textContent = index !== hazard ? T.empty :
        (id === order[0] ? T.stream : T.asteroid);
      lane.dataset.blocked = String(index === hazard);
      lane.disabled = false;
    }
    feedback.textContent = T.scene + (record.name[lang] || record.name.en || record.name.vi) + T.choose;
    fact.textContent = (record.fact[lang] || record.fact.en || record.fact.vi);
    fact.hidden = true;
    source.href = citation.url;
    source.textContent = T.source + citation.publisher;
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
        feedback.textContent = T.blocked;
        return;
      }
      active = false;
      round += 1;
      feedback.textContent = T.safe;
      fact.hidden = false;
      source.hidden = false;
      start.textContent = T.next;
      start.hidden = false;
      start.focus();
      for (const option of lanes) option.disabled = true;
    });
  }
})();
