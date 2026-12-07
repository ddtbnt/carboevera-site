(() => {
  const audio = document.querySelector("#chapter-narration");
  if (!audio) return;

  const controls = document.querySelector("#chapter-listen-options");
  const speed = document.querySelector("#chapter-listen-speed");
  const sleep = document.querySelector("#chapter-listen-sleep");
  const status = document.querySelector("#chapter-listen-status");
  const track = audio.querySelector("source").getAttribute("src");
  const progressKey = `carboevera:listen:${track}`;
  let deadline = 0;
  let timer = 0;
  let lastSaved = 0;

  function savePosition() {
    if (!Number.isFinite(audio.duration)) return;
    const position = audio.ended || audio.duration - audio.currentTime < 2
      ? 0 : audio.currentTime;
    try {
      localStorage.setItem(progressKey, String(position));
    } catch {
      // Playback also works when storage is unavailable.
    }
  }

  function checkTimer() {
    if (!deadline || Date.now() < deadline) return;
    sleep.value = "0";
    cancelTimer();
    audio.pause();
    status.textContent = "Paused by the sleep timer.";
  }

  function cancelTimer() {
    clearTimeout(timer);
    deadline = 0;
    timer = 0;
  }

  speed.addEventListener("change", () => {
    audio.playbackRate = Number(speed.value);
  });

  sleep.addEventListener("change", () => {
    cancelTimer();
    const minutes = Number(sleep.value);
    status.textContent = minutes ? `Pause in ${minutes} minutes.` : "Sleep timer off.";
    if (minutes > 0) {
      deadline = Date.now() + minutes * 60000;
      timer = setTimeout(checkTimer, minutes * 60000);
    }
  });

  audio.addEventListener("loadedmetadata", () => {
    try {
      const position = Number(localStorage.getItem(progressKey));
      if (position > 0 && position < audio.duration - 2) audio.currentTime = position;
    } catch {
      // Start at the beginning when storage is unavailable.
    }
    audio.playbackRate = Number(speed.value);
  });

  audio.addEventListener("timeupdate", () => {
    checkTimer();
    if (Date.now() - lastSaved >= 5000) {
      lastSaved = Date.now();
      savePosition();
    }
  });

  audio.addEventListener("pause", savePosition);
  audio.addEventListener("seeked", savePosition);
  audio.addEventListener("ended", () => {
    savePosition();
    cancelTimer();
    sleep.value = "0";
    status.textContent = "";
  });
  window.addEventListener("pagehide", savePosition);
  document.addEventListener("visibilitychange", checkTimer);
  controls.hidden = false;
})();
