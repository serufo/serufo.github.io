# Versões do site em inglês, espanhol e italiano

As páginas em português continuam sendo a fonte. As cópias em `en/`, `es/` e `it/` são geradas por `i18n/construir.py` a partir delas e dos dicionários `en.json`, `es.json` e `it.json`.

Páginas traduzidas (idiomas enxutos, decisão de 22/12/2026): só início, Aulas e Consultoria. Séries, Novidades e IA sem complicação ficam só em português; as URLs antigas en/es/it dessas seções são redirecionamentos para a versão pt, e os links das versões traduzidas levam para as páginas em português.

## Depois de mudar uma página em português

1. `python3 i18n/construir.py gerar`
2. Se ele listar textos sem tradução, acrescente-os nos três arquivos JSON (`"textos"`), mantendo as marcas `<1>…</1>` no mesmo lugar.
3. Rode `gerar` de novo e confira as páginas.
4. Rode `python3 gerar_sitemap.py` (ele também roda `aplicar_seo.py`, que recoloca os dados estruturados e os cartões de compartilhamento).

O comando também insere, entre as marcas `<!--i18n:inicio-->` e `<!--i18n:fim-->`, os links `hreflang` e o seletor de idioma nas páginas em português. Ele é idempotente: rodar duas vezes dá o mesmo resultado.
