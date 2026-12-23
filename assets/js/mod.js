// The mods' pages: a clip plays while it is on screen and rests otherwise. With
// reduced motion nothing starts by itself; the clips keep their own controls.
(() => {
  const nav = document.querySelector(".nav");
  const onScroll = () => nav.classList.toggle("is-scrolled", window.scrollY > 24);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const clips = Array.from(document.querySelectorAll(".clip video"));
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const seen = new Set();
  const stopped = new WeakSet();   // paused by the visitor: do not start it again
  let ours = false;

  const settle = () => {
    ours = true;
    for (const clip of clips) {
      const on = seen.has(clip) && !document.hidden && !still.matches && !stopped.has(clip);
      if (on) clip.play().catch(() => {});
      else if (!clip.paused && (!seen.has(clip) || document.hidden)) clip.pause();
    }
    setTimeout(() => { ours = false; }, 50);
  };

  for (const clip of clips) {
    clip.addEventListener("pause", () => { if (!ours && !clip.ended) stopped.add(clip); });
    clip.addEventListener("play", () => { stopped.delete(clip); });
  }
  const watch = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting) seen.add(e.target);
      else seen.delete(e.target);
    }
    settle();
  }, { threshold: .35 });
  clips.forEach((clip) => watch.observe(clip));
  document.addEventListener("visibilitychange", settle);
  still.addEventListener("change", settle);
})();
