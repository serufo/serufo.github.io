# Banco de dados do site: passo a passo para ligar

Enquanto `assets/dados/config.js` estiver vazio, o mural, as curtidas e os comentários funcionam em **modo de demonstração** (tudo fica só no aparelho de quem testa). Estes passos ligam o banco de verdade. Leva uns 30 minutos.

## 1. Criar o projeto no Supabase (grátis)
1. Entre em https://supabase.com com a sua conta do GitHub e crie um projeto (região São Paulo, `sa-east-1`).
2. Guarde a senha do banco num lugar seguro (ela não vai para o site).
3. Em **SQL Editor**, cole todo o arquivo `supabase/esquema.sql` e clique em **Run**.

## 2. Login com Google
1. No Google Cloud Console, crie um projeto, configure a **tela de consentimento OAuth** (nome "Serufo", seu e-mail de suporte, domínio `serufo.github.io`).
2. Crie uma credencial **ID do cliente OAuth** do tipo "Aplicativo da Web".
   - Origem autorizada: `https://serufo.github.io`
   - URI de redirecionamento: a que o Supabase mostra em **Authentication > Sign In / Providers > Google** (termina em `/auth/v1/callback`).
3. Cole o ID e a chave secreta do cliente no Supabase, em **Authentication > Sign In / Providers > Google**, e ative.

## 3. Login com GitHub e por e-mail
1. GitHub: **Settings > Developer settings > OAuth Apps > New**. Homepage `https://serufo.github.io`, callback = a mesma URL `/auth/v1/callback` do Supabase. Cole o Client ID e o segredo em **Providers > GitHub**.
2. E-mail: já vem ligado (link mágico). O envio grátis do Supabase é limitado a poucos e-mails por hora; para mais, configure um SMTP próprio (por exemplo Brevo ou Resend) em **Authentication > Emails > SMTP**.
3. Em **Authentication > URL Configuration**: Site URL `https://serufo.github.io` e, em Redirect URLs, `https://serufo.github.io/**`.

## 4. Ligar o site
1. Em **Project Settings > API Keys**, copie a **URL do projeto** e a **chave publicável** (ou "anon").
2. Cole as duas em `assets/dados/config.js`. Essas duas podem ficar públicas: quem protege os dados são as regras do `esquema.sql`.
3. **Nunca** cole no site a chave `service_role` nem a chave privada VAPID.

## 5. Notificações push (opcional, pode ficar para depois)
1. Gere as chaves VAPID: `npx web-push generate-vapid-keys`.
2. A pública vai em `vapidPublica` no `config.js`.
3. No Supabase, **Edge Functions > Secrets**: `VAPID_PUBLICA`, `VAPID_PRIVADA`, `VAPID_CONTATO` (`mailto:seu-email`) e `AVISO_SEGREDO` (uma senha sua).
4. Publique a função `supabase/functions/enviar-aviso` (pelo painel ou `supabase functions deploy enviar-aviso --no-verify-jwt`).

## 6. Mandar um aviso push
```
curl -X POST https://SEU-PROJETO.supabase.co/functions/v1/enviar-aviso \
  -H "x-aviso-segredo: SUA_SENHA" -H "Content-Type: application/json" \
  -d '{"titulo":"Episódio novo","texto":"Saiu o episódio 6 de Antes de assinar","url":"https://serufo.github.io/series/antes-de-assinar.html"}'
```

## 7. Avisos por e-mail
**Resumo semanal (28/12/2026):** os formulários do resumo semanal, que não pedem conta, gravam no banco pela função `inscrever_resumo`. Para ligar: rode `atualizacao-2026-12-28-resumo-semanal.sql` no SQL Editor **antes** de publicar o site novo. Ninguém lê a lista pelo site; para ver ou exportar, use as consultas do fim desse arquivo no painel. Cada inscrito tem um link de cancelamento (`/resumo/cancelar.html?t=` + `token_cancelar`) para pôr nos e-mails. O destino dos formulários fica em `assets/captura.js` (banco do site ou, se um dia quiser, o endereço de um formulário do Kit).

O site só guarda quem marcou "Receber por e-mail". Para mandar, exporte a lista (consulta no fim do `esquema.sql`) para o serviço de e-mail que você escolher (Kit, Brevo...). Atualize a página de privacidade se o serviço mudar.

## 8. Moderação
- Avisos pela tela de moderação (28/12/2026): na aba Avisos você escolhe tema (cor e ícone), título, texto, link, imagem e até 2 botões, manda um teste só para os seus aparelhos e depois para todos. Para ligar: rode `atualizacao-2026-12-28-avisos.sql` no SQL Editor e publique de novo a função `enviar-aviso` com o código novo de `supabase/functions/enviar-aviso/index.ts` (no painel: Edge Functions > enviar-aviso > Code, cole e clique em Deploy; deixe "Verify JWT" desligado, porque a própria função confere se a conta é moderadora).
- Foto do login (28/12/2026): em Minha conta, quem entrou com Google ou GitHub pode marcar "Mostrar a foto do meu login"; aí a foto aparece ao lado do apelido no mural e nos comentários. Para ligar: rode `atualizacao-2026-12-28-foto.sql` no SQL Editor antes de publicar o site novo.
- Arcade por semana (28/12/2026): nos três jogos da dengue, a partida do arcade vai para o mural no fim de cada semana vencida e é atualizada na seguinte (mesma linha, coluna `rodada`). Assim, quem fecha o navegador não perde a semana. Para ligar: rode `atualizacao-2026-12-28-arcade-por-semana.sql` no SQL Editor antes de publicar o site novo.
- Mural dos jogos 2 e 3 (27/12/2026): se o banco já existia, rode uma vez `atualizacao-2026-12-27-arcade-jogos-2-e-3.sql` no SQL Editor. Sem ele, as partidas dos jogos 2 e 3 dão "Jogo desconhecido".
- Tela de moderação no site: https://serufo.github.io/moderacao/ (fora do menu e da busca). Entre com a conta marcada como moderadora para aprovar, esconder, apagar e bloquear. Se o banco já existia antes de 27/12/2026, rode uma vez `atualizacao-2026-12-27-moderacao.sql` no SQL Editor.
- Torne-se moderador: rode a primeira consulta do fim do `esquema.sql` com o seu e-mail.
- O primeiro comentário de cada pessoa e qualquer comentário com link ficam **pendentes** até você aprovar (Table Editor > comentarios > status = publicado).
- 3 denúncias escondem um comentário até você olhar.
- Partidas com placar impossível são gravadas como **suspeitas** e não aparecem no mural.
- Para bloquear alguém: Table Editor > perfis > banido = true.

## Limites do plano grátis (conferidos em 27/12/2026)
50 mil usuários por mês, banco de 500 MB, 5 GB de tráfego, 500 mil chamadas de função. **O projeto pausa depois de 1 semana sem nenhum acesso**; qualquer visita ao mural ou a uma página com comentários conta como acesso.
