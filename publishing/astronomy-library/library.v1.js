/* Search already-readable static cards. No data requests or dependencies. */
(() => {
  "use strict";
  const tools = document.querySelector("[data-astro-tools]");
  if (!tools) return;
  const search = tools.querySelector("[data-astro-search]");
  const filters = Array.from(tools.querySelectorAll("[data-astro-filter]"));
  const count = document.querySelector("[data-astro-count]");
  const empty = document.querySelector("[data-astro-empty]");
  const contents = document.querySelector("[data-astro-contents]");
  const normalize = text => text
    .normalize("NFD").toLowerCase().replace(/[\u0300-\u036f]/g, "")
    .replace(/đ/g, "d").replace(/[^\p{L}\p{N}]+/gu, " ").trim();
  const groups = Array.from(document.querySelectorAll("[data-astro-group]")).map(group => ({
    group,
    cards: Array.from(group.querySelectorAll("[data-astro-record]")).map(card => ({
      card,
      text: normalize(card.dataset.search),
    })),
  }));
  const links = new Map(Array.from(contents.querySelectorAll("a[href^='#']")).map(link => [link.hash.slice(1), link.closest("li")]));
  const english = document.documentElement.lang.startsWith("en");
  const format = new Intl.NumberFormat(english ? "en-US" : "vi");
  const total = groups.reduce((sum, {cards}) => sum + cards.length, 0);

  function apply() {
    const words = normalize(search.value).split(/\s+/).filter(Boolean);
    const active = filters.filter(filter => filter.value);
    let matches = 0;
    for (const {group, cards} of groups) {
      let visible = 0;
      for (const {card, text} of cards) {
        const ok = words.every(word => text.includes(word)) &&
          active.every(filter => card.dataset[filter.dataset.astroFilter] === filter.value);
        card.hidden = !ok;
        if (ok) visible++;
      }
      group.hidden = !visible;
      const link = links.get(group.id);
      if (link) link.hidden = !visible;
      matches += visible;
    }
    const filtered = active.length || words.length;
    const message = english
      ? (filtered ? `${format.format(matches)} of ${format.format(total)} entries match`
        : `${format.format(total)} entries in the library`)
      : (filtered ? `${format.format(matches)} / ${format.format(total)} mục phù hợp`
        : `${format.format(total)} mục trong kho`);
    if (count.textContent !== message) count.textContent = message;
    empty.hidden = Boolean(matches);
    contents.hidden = !matches;
  }

  function reset() {
    search.value = "";
    filters.forEach(filter => { filter.value = ""; });
    apply();
  }

  function revealHash() {
    // Following a related record link should work even if it is filtered out.
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); }
    catch { return; }
    const target = document.getElementById(id);
    if (!target || !target.matches("[data-astro-record]") || !target.hidden) return;
    reset();
    target.scrollIntoView();
  }

  search.addEventListener("input", apply);
  filters.forEach(filter => filter.addEventListener("change", apply));
  tools.querySelector("[data-astro-clear]").addEventListener("click", () => {
    reset();
    search.focus();
  });
  window.addEventListener("hashchange", revealHash);
  tools.hidden = false;
  apply();
  revealHash();
})();
