// Click a diagram to open a local, accessible viewer. Native links remain a fallback.
(() => {
 const dialog = document.getElementById('diagram-dialog');
 if (!dialog || typeof dialog.showModal !== 'function') return;
 const enlarged = document.getElementById('enlarged');
 const title = document.getElementById('diagram-title');
 let width = 100;
 const view = () => { enlarged.style.width = width + '%'; };
 document.querySelectorAll('a.zoom').forEach(link => {
   link.addEventListener('click', event => {
     if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
     const src = link.querySelector('img');
     if (!src) return;
     event.preventDefault();
     enlarged.src = src.src;
     enlarged.alt = src.alt;
     title.textContent = link.getAttribute('aria-label').replace('Enlarge ', '');
     width = 100;
     view();
     dialog.showModal();
     dialog.querySelector('.zoom-area').scrollTo(0, 0);
   });
 });
 document.getElementById('zoom-in').addEventListener('click', () => { width = Math.min(350, width + 25); view(); });
 document.getElementById('zoom-out').addEventListener('click', () => { width = Math.max(100, width - 25); view(); });
 document.getElementById('zoom-reset').addEventListener('click', () => { width = 100; view(); });
 document.getElementById('zoom-close').addEventListener('click', () => dialog.close());
 dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
})();
