// Supabase Edge Function: envia uma notificação push para quem pediu avisos.
// Uso (só você, com o segredo): veja supabase/LEIA-ME.md, passo 6.
// Segredos necessários (Edge Functions > Secrets):
//   AVISO_SEGREDO      senha que só você conhece
//   VAPID_PUBLICA      chave pública VAPID (a mesma do assets/dados/config.js)
//   VAPID_PRIVADA      chave privada VAPID (nunca vai para o site)
//   VAPID_CONTATO      mailto:seu-email (o padrão Web Push pede um contato)
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("Use POST", { status: 405 });
  if (req.headers.get("x-aviso-segredo") !== Deno.env.get("AVISO_SEGREDO")) {
    return new Response("Sem permissão", { status: 401 });
  }
  const { titulo, texto, url } = await req.json();
  if (!titulo || !texto) return new Response("Faltam titulo e texto", { status: 400 });
  const destino = typeof url === "string" && url.startsWith("https://serufo.github.io/") ? url : "https://serufo.github.io/";

  webpush.setVapidDetails(Deno.env.get("VAPID_CONTATO")!, Deno.env.get("VAPID_PUBLICA")!, Deno.env.get("VAPID_PRIVADA")!);
  const banco = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

  const { data, error } = await banco
    .from("push_inscricoes")
    .select("endpoint, p256dh, auth_chave, perfis!inner(aviso_push)")
    .eq("perfis.aviso_push", true);
  if (error) return new Response(error.message, { status: 500 });

  const corpo = JSON.stringify({ titulo: String(titulo).slice(0, 80), texto: String(texto).slice(0, 200), url: destino });
  let enviados = 0, removidos = 0, falhas = 0;
  for (const i of data ?? []) {
    try {
      await webpush.sendNotification({ endpoint: i.endpoint, keys: { p256dh: i.p256dh, auth: i.auth_chave } }, corpo, { TTL: 86400 });
      enviados++;
    } catch (e) {
      const st = (e as { statusCode?: number }).statusCode;
      if (st === 404 || st === 410) { await banco.from("push_inscricoes").delete().eq("endpoint", i.endpoint); removidos++; }
      else falhas++;
    }
  }
  return Response.json({ enviados, removidos, falhas });
});
