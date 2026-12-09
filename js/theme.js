// Theme switcher: 'dark' (Atelier) and 'paper' (Miaokatze warm parchment).
const KEY = 'to-theme';
const LABELS = {
  en: { dark: 'Atelier', paper: 'Paper' },
  pt: { dark: 'Ateliê', paper: 'Papel' },
  zh: { dark: '暗色', paper: '纸张' },
};

export function currentTheme() {
  try {
    return localStorage.getItem(KEY) || 'dark';
  } catch {
    return 'dark';
  }
}

export function applyTheme(theme) {
  const t = theme === 'paper' ? 'paper' : 'dark';
  document.documentElement.dataset.theme = t;
  try {
    localStorage.setItem(KEY, t);
  } catch {}
  const lang = document.documentElement.lang?.startsWith('pt')
    ? 'pt'
    : document.documentElement.lang?.startsWith('zh')
      ? 'zh'
      : 'en';
  document.querySelectorAll('[data-theme-label]').forEach((el) => {
    el.textContent = LABELS[lang][t];
  });
  document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
    btn.setAttribute('aria-pressed', String(t === 'paper'));
  });
}

export function initTheme() {
  applyTheme(currentTheme());
  document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
    btn.onclick = () => applyTheme(currentTheme() === 'dark' ? 'paper' : 'dark');
  });
}
