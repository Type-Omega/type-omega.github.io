// Tiny EN / PT / ZH switch: data-i18n (text), data-i18n-html (markup), data-i18n-ph (placeholder).
const T = {
  pt: {'nav.home':'Início','guides.title':'Guias','guides.lead':'O livro de quests capítulo a capítulo, os artigos longos da wiki e os guias das megaestruturas, por tier.','guides.all':'← Todos os guias','docs.title':'Documentação','docs.lead':'Instalação, memória, Android, sistemas do pack e como contribuir. Textos em inglês, do README e do Dev-Doc.','cl.title':'Changelog','cl.lead':'Todas as versões do modpack e dos mods da org, da mais nova para a mais antiga.','cr.title':'Créditos','cr.lead':'Quem fez o Type Omega, os projetos em que ele se apoia e todos os mods do pack.','nav.docs':'Documentação','nav.changelog':'Changelog','nav.credits':'Créditos','nav.prog':'Progressão','nav.guides':'Guias','nav.pack':'Modpack','pack.title':'O modpack','pack.lead':'GregTech CEu Modern 1.20.1 · megafábricas, química real, megaestruturas. Gratuito e de código aberto.','pack.dl':'Download','pack.about':'Sobre','pack.roadmap':'Roadmap','prog.title':'Progressão','prog.lead':'Type Omega segue a escala de Kardashev. O Tipo 0 é a escalada no planeta, do primeiro fogo à fusão, contada pelo livro de quests; cada tipo seguinte abre com megaestruturas.','nav.megas':'Megaestruturas','nav.wiki':'Wiki',
    'hero.title':'Da caldeira a vapor<br>a <em>levantar uma estrela.</em>',
    'hero.lead':'Type Omega é um modpack de GregTech sobre megafábricas: química real, linhas longas de produção e megaestruturas construídas bloco a bloco, do Tipo 0 a uma civilização que colhe estrelas.',
    'hero.search':'Buscar máquinas, itens, megaestruturas…','hero.get':'Baixar o modpack','hero.megas':'Ver megaestruturas',
    'hero.hint':'Arraste para girar · role para aproximar','megas.title':'Megaestruturas','wiki.search':'Buscar nome ou id…',
    'megas.lead':'Construídas bloco a bloco, fase a fase. Cada uma gira, brilha e funciona no jogo; abra uma para girá-la em 3D.',
    'hero.wiki':'Explorar Wiki','home.mods.eyebrow':'Ecossistema do pack','home.mods.title':'De caldeiras a vapor a megaestruturas estelares.',
    'home.mods.lead':'Escolha um módulo para abrir a enciclopédia completa, guias de progressão e receitas.',
    'home.types.eyebrow':'Navegar por categoria','home.types.title':'Índice rápido da enciclopédia'},
  zh: {'nav.home':'首页','guides.title':'指南','guides.lead':'按章节整理的任务书、长篇百科文章与巨构指南，按等级排序。','guides.all':'← 全部指南','docs.title':'文档','docs.lead':'安装、内存、安卓、整合包系统与贡献方式。内容为英文，来自 README 与开发文档。','cl.title':'更新日志','cl.lead':'整合包与组织模组的全部版本，从新到旧。','cr.title':'致谢','cr.lead':'Type Omega 的制作者、所依托的项目，以及整合包中的全部模组。','nav.docs':'文档','nav.changelog':'更新日志','nav.credits':'致谢','nav.prog':'进程','nav.guides':'指南','nav.pack':'整合包','pack.title':'整合包','pack.lead':'格雷科技 CEu Modern 1.20.1 · 巨型工厂、真实化学、巨构。免费且开源。','pack.dl':'下载','pack.about':'简介','pack.roadmap':'路线图','prog.title':'进程','prog.lead':'Type Omega 遵循卡尔达肖夫等级。0 型是在行星上从第一把火到聚变的攀升，由任务书讲述；之后的每一型都以巨构开启。','nav.megas':'巨构','nav.wiki':'百科',
    'hero.title':'从一台蒸汽锅炉<br>到<em>托举一颗恒星。</em>',
    'hero.lead':'Type Omega 是一个以巨型工厂为核心的格雷科技整合包：真实化学、长生产线，以及逐块建造的巨构，从 0 型文明走向采集恒星的文明。',
    'hero.search':'搜索机器、物品、巨构…','hero.get':'下载整合包','hero.megas':'浏览巨构','hero.hint':'拖动旋转 · 滚轮缩放','megas.title':'巨构','wiki.search':'搜索名称或 ID…','megas.lead':'逐块、逐阶段建造。每座巨构都会在游戏中旋转、发光并运转；点开即可 3D 环绕查看。',
    'hero.wiki':'浏览百科','home.mods.eyebrow':'整合包核心生态','home.mods.title':'从手边的小机器，到整座恒星级巨构。',
    'home.mods.lead':'选择一个模组或系统，直接翻开百科词条、配方界面与玩法指南。',
    'home.types.eyebrow':'按分类浏览','home.types.title':'百科快速索引'},
};
const EN = {};
let current = 'en';
const listeners = [];
export const lang = () => current;
export const onLang = (f) => listeners.push(f);
export function i18n() {
  const apply = (lang) => {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : lang;
    const t = T[lang] || {};
    document.querySelectorAll('[data-i18n]').forEach((e) => { const k = e.dataset.i18n; EN[k] ??= e.textContent; e.textContent = t[k] ?? EN[k]; });
    document.querySelectorAll('[data-i18n-html]').forEach((e) => { const k = e.dataset.i18nHtml; EN[k] ??= e.innerHTML; e.innerHTML = t[k] ?? EN[k]; });
    document.querySelectorAll('[data-i18n-ph]').forEach((e) => { const k = e.dataset.i18nPh; EN[k] ??= e.placeholder; e.placeholder = t[k] ?? EN[k]; });
    document.querySelectorAll('.lang button').forEach((b) => b.classList.toggle('on', b.dataset.lang === lang));
    try { localStorage.setItem('lang', lang); } catch {}
    current = lang;
    listeners.forEach((f) => f(lang));
  };
  document.querySelectorAll('.lang button').forEach((b) => b.onclick = () => apply(b.dataset.lang));
  let lang = 'en';
  try { lang = localStorage.getItem('lang') || (navigator.language.startsWith('pt') ? 'pt' : navigator.language.startsWith('zh') ? 'zh' : 'en'); } catch {}
  apply(lang);
}
