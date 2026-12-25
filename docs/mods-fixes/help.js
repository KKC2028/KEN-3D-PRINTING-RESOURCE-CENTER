(() => {
  const form = document.getElementById('guide-filters');
  if (form) {
    const query = document.getElementById('guide-query');
    const model = document.getElementById('model');
    const category = document.getElementById('category');
    const count = document.getElementById('guide-count');
    const none = document.getElementById('no-guides');
    const cards = [...document.querySelectorAll('[data-guide]')];
    const normalize = s => s.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
    function filter() {
      const terms = normalize(query.value).split(/\s+/).filter(Boolean);
      let visible = 0;
      cards.forEach(card => {
        const haystack = normalize(card.textContent + ' ' + card.dataset.categories);
        const match = terms.every(term => haystack.includes(term)) &&
          (!model || !model.value || model.value === card.dataset.model) &&
          (!category.value || card.dataset.categories.split('|').includes(category.value));
        card.hidden = !match;
        if (match) visible++;
      });
      count.textContent = visible + (visible === 1 ? ' matching guide' : ' matching guides');
      none.hidden = visible !== 0;
    }
    query.addEventListener('input', filter);
    category.addEventListener('change', filter);
    if (model) model.addEventListener('change', filter);
    document.getElementById('clear-filters').addEventListener('click', () => {
      query.value = ''; category.value = ''; if (model) model.value = ''; filter(); query.focus();
    });
    form.hidden = false;
    filter();
  }
  document.querySelectorAll('.copy-code').forEach(button => {
    if (!navigator.clipboard || !navigator.clipboard.writeText) return;
    const code = button.parentElement.querySelector('code');
    button.hidden = false;
    button.addEventListener('click', async () => {
      const status = document.getElementById('copy-status');
      try {
        await navigator.clipboard.writeText(code.textContent);
        button.textContent = 'Copied!';
        if (status) status.textContent = 'Code copied to clipboard.';
        setTimeout(() => { button.textContent = 'Copy code'; }, 1800);
      } catch {
        button.textContent = 'Select code manually';
        if (status) status.textContent = 'Clipboard unavailable. Select and copy the code manually.';
      }
    });
  });
})();
