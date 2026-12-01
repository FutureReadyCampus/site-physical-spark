(() => {
  const $ = window.jQuery;
  if (!$?.scrollify) return;

  const desktop = matchMedia('(prefers-reduced-motion: no-preference) and (hover: hover) and (pointer: fine)');
  const section = '#landing > .hero, .reading-chapter > section, .reading-flow > #play, #landing + footer';
  const nativeControls = 'input, textarea, select, [contenteditable], video, canvas, .ps-nav, .reading-sidebar';
  const root = document.documentElement;
  let listeners;

  function syncAnchor() {
    const target = document.getElementById(location.hash.slice(1));
    const panel = target?.closest(section) || target?.querySelector(section);
    const index = [...document.querySelectorAll(section)].indexOf(panel);
    if (index < 0) return;
    if ($.scrollify.currentIndex() !== index) $.scrollify.instantMove(index);
    target.scrollIntoView({ block: 'start', behavior: 'instant' });
  }

  function update() {
    if (listeners) {
      listeners.abort();
      $('html, body').stop();
      $.scrollify.destroy();
      listeners = undefined;
      root.classList.remove('landing-paging');
    }
    if (!desktop.matches) return;

    root.classList.add('landing-paging');
    $.scrollify({
      section,
      offset: -parseFloat(getComputedStyle(root).scrollPaddingTop),
      scrollSpeed: 360,
      easing: 'swing',
      setHeights: false,
      overflowScroll: true,
      updateHash: false,
      touchScroll: false,
      standardScrollElements: nativeControls
    });

    listeners = new AbortController();
    const options = { signal: listeners.signal };
    syncAnchor();
    window.addEventListener('wheel', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey ||
          Math.abs(event.deltaX) >= Math.abs(event.deltaY)) event.stopImmediatePropagation();
    }, { ...options, capture: true, passive: true });
    window.addEventListener('hashchange', syncAnchor, options);
    window.addEventListener('keydown', event => {
      if (event.key !== ' ' || event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey ||
          event.target.closest?.(nativeControls + ', button, summary, [role="button"]')) return;

      // Scrollify handles Page Up/Down, including native scrolling inside tall sections.
      const pageKey = $.Event('keydown', { keyCode: event.shiftKey ? 33 : 34, target: event.target });
      $(window).triggerHandler(pageKey);
      if (pageKey.isDefaultPrevented()) event.preventDefault();
    }, options);
  }

  desktop.addEventListener('change', update);
  update();
})();
