/* Chaves públicas do banco do site. Vazias = modo de demonstração (dados só neste aparelho).
   Depois de criar o projeto no Supabase, cole aqui a URL e a chave publicável (anon).
   Essas duas podem ficar no site: quem protege o banco são as regras do esquema.sql.
   Nunca cole aqui a chave "service_role" nem a chave privada VAPID. */
window.SERUFO_DADOS_CONFIG = {
  url: 'https://pikfdfvhaokelevpyjii.supabase.co',          // ex.: https://abcdefgh.supabase.co
  chave: 'sb_publishable_uEVFuSpDeEh_Ai2Tts4K2A_x7fUJwZu',        // chave publicável (sb_publishable_... ou anon)
  vapidPublica: ''  // chave pública VAPID para notificações push
};
