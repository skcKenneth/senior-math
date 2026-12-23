(() => {
  // Loading the local record summary and the resume list changes the target's
  // position after the browser has already visited the initial fragment.
  const retry = document.getElementById('retry');
  if (!retry || location.hash !== '#retry') return;
  const rows = retry.querySelector('[data-learning-list="wrong"]');
  let shown = document.readyState === 'complete';
  let done = false;
  const watch = new MutationObserver(align);
  function align() {
    if (done || !shown || !rows.childElementCount) return;
    done = true;
    watch.disconnect();
    requestAnimationFrame(() => {
      if (location.hash === '#retry') retry.scrollIntoView({block:'start', behavior:'instant'});
    });
  }
  function cancel() { done = true; watch.disconnect(); }
  // Delayed loading must not take focus or pull someone back after they navigate.
  for (const event of ['wheel','pointerdown','keydown','pagehide']) {
    addEventListener(event, cancel, {once:true, passive:true});
  }
  watch.observe(rows, {childList:true});
  addEventListener('pageshow', () => { shown = true; align(); }, {once:true});
  align();
})();
