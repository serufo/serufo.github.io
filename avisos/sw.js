/* Avisos do serufo.github.io: recebe notificações push e abre a página ao tocar.
   Escopo /avisos/ para não mexer em outros service workers do site.
   Só aceita links, ícones e imagens do próprio site. */
const SITE = 'https://serufo.github.io/';
const doSite = (u, padrao) => (typeof u === 'string' && u.startsWith(SITE) ? u : padrao);
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (err) { d = { texto: e.data && e.data.text() }; }
  const url = doSite(d.url, SITE);
  const botoes = Array.isArray(d.botoes) ? d.botoes.slice(0, 2) : [];
  const opcoes = {
    body: d.texto || 'Tem conteúdo novo para você.',
    icon: doSite(d.icone, SITE + 'assets/avisos-icone.png'),
    badge: doSite(d.selo, SITE + 'assets/avisos/selo-novidade.png'),
    data: { url, botoes: botoes.map(b => doSite(b && b.url, url)) },
    actions: botoes.map((b, i) => ({ action: 'b' + i, title: String((b && b.titulo) || '').slice(0, 24) })),
    tag: typeof d.tag === 'string' ? d.tag : undefined,
    requireInteraction: d.exigirToque === true,
    vibrate: [120, 60, 120],
    lang: 'pt-BR', timestamp: Date.now()
  };
  const img = doSite(d.imagem, '');
  if (img) opcoes.image = img;
  e.waitUntil(self.registration.showNotification(String(d.titulo || 'Novidade no site do Serufo').slice(0, 80), opcoes));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const dados = e.notification.data || {};
  const i = /^b(\d)$/.test(e.action) ? +e.action.slice(1) : -1;
  const url = (i >= 0 && dados.botoes && dados.botoes[i]) || dados.url || SITE;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(lista => {
    for (const c of lista) if (c.url === url && 'focus' in c) return c.focus();
    return self.clients.openWindow(url);
  }));
});
