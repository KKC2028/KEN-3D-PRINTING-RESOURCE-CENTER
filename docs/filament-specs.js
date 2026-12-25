(() => {
  const controls = document.querySelector('.spec-tools');
  if (!controls) return;
  const input = document.getElementById('spec-search');
  const count = document.getElementById('spec-count');
  const empty = document.getElementById('spec-empty');
  const items = [...document.querySelectorAll('[data-spec]')];
  const normalize = s => s.toLocaleLowerCase().trim();
  function filter() {
    const terms = normalize(input.value).split(/\s+/).filter(Boolean);
    let n = 0;
    for (const item of items) {
      const name = normalize(item.querySelector('summary').textContent);
      const visible = terms.every(term => name.includes(term));
      item.hidden = !visible;
      if (visible) n++;
    }
    count.textContent = n + (n === 1 ? ' matching material' : ' matching materials');
    empty.hidden = n !== 0;
  }
  input.addEventListener('input', filter);
  document.getElementById('spec-clear').addEventListener('click', () => { input.value = ''; filter(); input.focus(); });
  controls.hidden = false;
  filter();
})();
