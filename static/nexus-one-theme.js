class NoThemeToggle extends HTMLElement {
  connectedCallback() {
    const stored = localStorage.getItem('no-theme') || 'light';
    document.documentElement.setAttribute('data-theme', stored);
    this.render(stored);
    this.querySelector('button').addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme');
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('no-theme', next);
      this.render(next);
    });
  }
  render(theme) {
    const icon = theme === 'dark' ? '\u2600\uFE0F' : '\uD83C\uDF19';
    const label = theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode';
    this.innerHTML = `<button class="no-icon-btn" aria-label="${label}">${icon}</button>`;
  }
}
if (!customElements.get('no-theme-toggle')) {
  customElements.define('no-theme-toggle', NoThemeToggle);
}

class NoDepSearch extends HTMLElement {
  connectedCallback() {
    const deps = JSON.parse(this.getAttribute('data-deps') || '[]');
    const input = this.querySelector('input');
    const results = this.querySelector('.no-search__results');
    if (!input || !results) return;
    input.addEventListener('input', () => {
      const q = input.value.toLowerCase().trim();
      if (q.length < 1) { results.innerHTML = ''; results.style.display = 'none'; return; }
      const matches = deps.filter(d =>
        d.name.toLowerCase().includes(q) || d.version.includes(q)
      ).slice(0, 20);
      if (matches.length === 0) { results.innerHTML = ''; results.style.display = 'none'; return; }
      results.style.display = 'block';
      results.innerHTML = matches.map(d =>
        `<a class="no-search__item" href="/dep/${encodeURIComponent(d.name)}/${encodeURIComponent(d.version)}">
          <span class="no-search__item-name">${d.name}</span>
          <span class="no-search__item-version">${d.version}</span>
        </a>`
      ).join('');
    });
    document.addEventListener('click', (e) => {
      if (!this.contains(e.target)) { results.style.display = 'none'; }
    });
  }
}
if (!customElements.get('no-dep-search')) {
  customElements.define('no-dep-search', NoDepSearch);
}
