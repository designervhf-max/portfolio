(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Lembra a escolha de idioma
  document.querySelectorAll("[data-lang]").forEach((a) =>
    a.addEventListener("click", () => { try { localStorage.setItem("vhf-lang", a.dataset.lang); } catch {} })
  );

  // Entrada suave das seções
  const reveal = document.querySelectorAll(".rv");
  if (reduce || !("IntersectionObserver" in window)) {
    reveal.forEach((el) => el.classList.add("in"));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    reveal.forEach((el) => io.observe(el));
  }

  // Prévias em loop: só rodam quando aparecem na tela
  const loops = document.querySelectorAll("video[data-loop]");
  if (!reduce && "IntersectionObserver" in window) {
    const vo = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        const v = en.target;
        if (en.isIntersecting) { v.preload = "auto"; v.play().catch(() => {}); } else { v.pause(); }
      });
    }, { threshold: 0.25 });
    loops.forEach((v) => vo.observe(v));
  }

  // Só um vídeo com som tocando por vez
  document.addEventListener("play", (ev) => {
    const cur = ev.target;
    if (cur.hasAttribute("data-loop")) return;
    document.querySelectorAll("video:not([data-loop])").forEach((v) => { if (v !== cur) v.pause(); });
  }, true);

  // Janela de vídeo
  const vd = document.getElementById("vd");
  const vdVideo = vd && vd.querySelector("video");
  let opener = null;
  const close = (dlg) => dlg.open && dlg.close();
  document.querySelectorAll("[data-video]").forEach((btn) =>
    btn.addEventListener("click", () => {
      opener = btn;
      vdVideo.poster = btn.dataset.poster || "";
      vdVideo.src = btn.dataset.video;
      vd.querySelector(".ttl").textContent = btn.dataset.title || "";
      vd.showModal();
      vdVideo.play().catch(() => {});
    })
  );
  if (vd) {
    vd.addEventListener("close", () => { vdVideo.pause(); vdVideo.removeAttribute("src"); vdVideo.load(); opener && opener.focus(); });
  }

  // Galeria de imagens
  const lb = document.getElementById("lb");
  const items = [...document.querySelectorAll("[data-img]")];
  let idx = 0;
  const show = (i) => {
    idx = (i + items.length) % items.length;
    const im = lb.querySelector("img");
    im.src = items[idx].dataset.img;
    im.alt = items[idx].dataset.alt || "";
  };
  items.forEach((btn, i) => btn.addEventListener("click", () => { opener = btn; show(i); lb.showModal(); }));
  if (lb) {
    lb.querySelector(".prev").addEventListener("click", () => show(idx - 1));
    lb.querySelector(".next").addEventListener("click", () => show(idx + 1));
    lb.addEventListener("keydown", (ev) => {
      if (ev.key === "ArrowLeft") show(idx - 1);
      if (ev.key === "ArrowRight") show(idx + 1);
    });
    lb.addEventListener("close", () => opener && opener.focus());
  }

  // Carrossel do design
  document.querySelectorAll(".carousel").forEach((car) => {
    const track = car.querySelector(".dgrid");
    const prev = car.querySelector(".prev");
    const next = car.querySelector(".next");
    const step = () => track.clientWidth * 0.9;
    const update = () => {
      prev.disabled = track.scrollLeft < 4;
      next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
    };
    prev.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: reduce ? "auto" : "smooth" }));
    next.addEventListener("click", () => track.scrollBy({ left: step(), behavior: reduce ? "auto" : "smooth" }));
    track.addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    update();
  });

  // Fechar: botão × ou clique fora
  document.querySelectorAll("dialog").forEach((dlg) => {
    dlg.querySelector("[data-close]").addEventListener("click", () => close(dlg));
    dlg.addEventListener("click", (ev) => { if (ev.target === dlg) close(dlg); });
  });
})();
