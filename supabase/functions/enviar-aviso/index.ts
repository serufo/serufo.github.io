// Supabase Edge Function: envia uma notificação push para quem pediu avisos.
// Quem pode usar:
//   - a tela de moderação do site (serufo.github.io/moderacao/), com o login de uma conta moderadora;
//   - você pelo terminal, com o cabeçalho x-aviso-segredo (veja supabase/LEIA-ME.md).
// Publicar com:  supabase functions deploy enviar-aviso --no-verify-jwt
// Segredos (Edge Functions > Secrets):
//   AVISO_SEGREDO      senha que só você conhece (para o uso pelo terminal)
//   VAPID_PUBLICA      chave pública VAPID (a mesma do assets/dados/config.js)
//   VAPID_PRIVADA      chave privada VAPID (nunca vai para o site)
//   VAPID_CONTATO      mailto:seu-email (o padrão Web Push pede um contato)
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const SITE = "https://serufo.github.io/";
const TEMAS = ["novidade", "serie", "aula", "jogo", "alerta", "video"];
const ORIGENS = ["https://serufo.github.io", "https://raw.githack.com"]; // site e prévias
const urlDoSite = (u: unknown, padrao = SITE) => (typeof u === "string" && u.startsWith(SITE) ? u.slice(0, 300) : padrao);
const texto = (v: unknown, n: number) => String(v ?? "").replace(/\s+/g, " ").trim().slice(0, n);

Deno.serve(async (req) => {
  const origem = req.headers.get("origin") ?? "";
  const cors = {
    "Access-Control-Allow-Origin": ORIGENS.includes(origem) ? origem : SITE.slice(0, -1),
    "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info, x-aviso-segredo",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Vary": "Origin",
  };
  const resposta = (corpo: unknown, status = 200) => Response.json(corpo, { status, headers: cors });
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return new Response("Use POST", { status: 405, headers: cors });

  const banco = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

  // 1) quem está pedindo: segredo do terminal ou login de moderador
  let quem: string | null = null;
  const segredo = Deno.env.get("AVISO_SEGREDO");
  if (!(segredo && req.headers.get("x-aviso-segredo") === segredo)) {
    const token = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
    const { data: u } = token ? await banco.auth.getUser(token) : { data: { user: null } };
    if (!u?.user) return resposta({ erro: "Entre com a sua conta de moderador." }, 401);
    const { data: p } = await banco.from("perfis").select("moderador").eq("id", u.user.id).maybeSingle();
    if (!p?.moderador) return resposta({ erro: "Só moderadores podem enviar avisos." }, 403);
    quem = u.user.id;
  }

  let corpo: Record<string, unknown> = {};
  try { corpo = await req.json(); } catch { return resposta({ erro: "Pedido inválido." }, 400); }
  const modo = corpo.modo === "todos" || corpo.modo === "contar" ? corpo.modo : "teste";

  // 2) quantos vão receber
  const { count: inscritos } = await banco.from("push_inscricoes")
    .select("endpoint, perfis!inner(aviso_push)", { count: "exact", head: true }).eq("perfis.aviso_push", true);
  const meus = quem ? (await banco.from("push_inscricoes").select("endpoint", { count: "exact", head: true }).eq("user_id", quem)).count ?? 0 : 0;
  if (modo === "contar") return resposta({ inscritos: inscritos ?? 0, meus });
  if (modo === "teste" && !quem) return resposta({ erro: "O teste vai para os aparelhos da conta logada." }, 400);
  if (modo === "todos" && corpo.confirmar !== true) return resposta({ erro: "Confirme o envio para todos." }, 400);

  // 3) monta a notificação (só ícones, imagens e links do próprio site)
  const tema = TEMAS.includes(String(corpo.tema)) ? String(corpo.tema) : "novidade";
  const titulo = texto(corpo.titulo, 70), msg = texto(corpo.texto, 180);
  if (!titulo || !msg) return resposta({ erro: "Escreva o título e o texto." }, 400);
  const imagem = corpo.imagem === "capa" ? `${SITE}assets/avisos/capa-${tema}.jpg` : urlDoSite(corpo.imagem, "");
  const botoes = (Array.isArray(corpo.botoes) ? corpo.botoes : []).slice(0, 2)
    .map((b: { titulo?: unknown; url?: unknown }) => ({ titulo: texto(b?.titulo, 24), url: urlDoSite(b?.url) }))
    .filter((b) => b.titulo);
  const aviso = {
    titulo, texto: msg, url: urlDoSite(corpo.url), tema,
    icone: `${SITE}assets/avisos/icone-${tema}.png`, selo: `${SITE}assets/avisos/selo-${tema}.png`,
    imagem: imagem || undefined, botoes, exigirToque: corpo.exigirToque === true, tag: `aviso-${Date.now()}`,
  };

  // 4) envia
  let q = banco.from("push_inscricoes").select("endpoint, p256dh, auth_chave, user_id, perfis!inner(aviso_push)");
  q = modo === "teste" ? q.eq("user_id", quem!) : q.eq("perfis.aviso_push", true);
  const { data, error } = await q;
  if (error) return resposta({ erro: error.message }, 500);

  webpush.setVapidDetails(Deno.env.get("VAPID_CONTATO")!, Deno.env.get("VAPID_PUBLICA")!, Deno.env.get("VAPID_PRIVADA")!);
  const json = JSON.stringify(aviso);
  let enviados = 0, removidos = 0, falhas = 0;
  for (const i of data ?? []) {
    try {
      await webpush.sendNotification({ endpoint: i.endpoint, keys: { p256dh: i.p256dh, auth: i.auth_chave } }, json, { TTL: 86400, urgency: "normal" });
      enviados++;
    } catch (e) {
      const st = (e as { statusCode?: number }).statusCode;
      if (st === 404 || st === 410) { await banco.from("push_inscricoes").delete().eq("endpoint", i.endpoint); removidos++; }
      else falhas++;
    }
  }
  await banco.from("avisos_enviados").insert({ por: quem, modo, titulo, texto: msg, url: aviso.url, tema, enviados, removidos, falhas });
  return resposta({ modo, enviados, removidos, falhas, inscritos: inscritos ?? 0 });
});
