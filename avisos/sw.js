/* Avisos do serufo.github.io: recebe notificações push e abre a página ao tocar.
   Escopo /avisos/ para não mexer em outros service workers do site. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (err) { d = { texto: e.data && e.data.text() }; }
  const url = typeof d.url === 'string' && d.url.startsWith('https://serufo.github.io/') ? d.url : 'https://serufo.github.io/';
  e.waitUntil(self.registration.showNotification(d.titulo || 'Novidade no site do Serufo', {
    body: d.texto || 'Tem conteúdo novo para você.',
    icon: '/assets/avisos-icone.png', badge: '/assets/avisos-icone.png',
    data: { url }, lang: 'pt-BR'
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || 'https://serufo.github.io/';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(lista => {
    for (const c of lista) if (c.url === url && 'focus' in c) return c.focus();
    return self.clients.openWindow(url);
  }));
});
