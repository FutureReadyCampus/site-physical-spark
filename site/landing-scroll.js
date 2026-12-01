(() => {
  if (typeof Lenis !== 'function') return;

  const desktopMotion = matchMedia(
    '(prefers-reduced-motion: no-preference) and (hover: hover) and (pointer: fine)'
  );
  const sections = [...document.querySelectorAll('.reading-chapter > section, .reading-flow > #play')];
  let cleanup;

  function update() {
    cleanup?.();
    cleanup = undefined;
    if (!desktopMotion.matches) return;

    const listeners = new AbortController();
    const options = { signal: listeners.signal };
    let wheelStart;
    const lenis = new Lenis({
      autoRaf: true,
      anchors: true,
      allowNestedScroll: true,
      virtualScroll({ deltaX, deltaY, event }) {
        if (event.type !== 'wheel' || event.ctrlKey || event.metaKey || event.shiftKey ||
            Math.abs(deltaX) >= Math.abs(deltaY) ||
            event.target.closest?.('.reading-sidebar, .ps-nav')) return false;
        wheelStart ??= scrollY;
      }
    });

    function clearWheel() {
      wheelStart = undefined;
    }

    function stopWheel() {
      clearWheel();
      if (lenis.isScrolling === 'smooth') {
        lenis.scrollTo(scrollY, { immediate: true });
      }
    }

    window.addEventListener('scrollend', event => {
      if (!event.detail?.lenisScrollEnd || wheelStart === undefined) return;
      const travelled = scrollY - wheelStart;
      clearWheel();

      const inset = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop);
      const threshold = innerHeight * 0.12;
      for (const section of sections) {
        const distance = section.getBoundingClientRect().top - inset;
        // A small gesture must be able to leave the section it started on.
        if (Math.abs(distance) <= threshold && (travelled + distance) * Math.sign(travelled) > 2) {
          if (Math.abs(distance) > 1) lenis.scrollTo(scrollY + distance);
          break;
        }
      }
    }, options);

    window.addEventListener('hashchange', clearWheel, options);
    window.addEventListener('keydown', stopWheel, options);
    window.addEventListener('pointerdown', stopWheel, options);
    cleanup = () => {
      listeners.abort();
      lenis.destroy();
    };
  }

  desktopMotion.addEventListener('change', update);
  update();
})();
