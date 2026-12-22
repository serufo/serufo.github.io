# Versões do site em inglês, espanhol e italiano

As páginas em português continuam sendo a fonte. As cópias em `en/`, `es/` e `it/` são geradas por `i18n/construir.py` a partir delas e dos dicionários `en.json`, `es.json` e `it.json`.

Páginas traduzidas: início, Séries, Aulas (com Certificados), Consultoria, Novidades e IA sem complicação. Os guias de Novidades e as páginas de cada série continuam só em português, e os links das versões traduzidas levam para elas.

## Depois de mudar uma página em português

1. `python3 i18n/construir.py gerar`
2. Se ele listar textos sem tradução, acrescente-os nos três arquivos JSON (`"textos"`), mantendo as marcas `<1>…</1>` no mesmo lugar.
3. Rode `gerar` de novo e confira as páginas.

O comando também insere, entre as marcas `<!--i18n:inicio-->` e `<!--i18n:fim-->`, os links `hreflang` e o seletor de idioma nas páginas em português. Ele é idempotente: rodar duas vezes dá o mesmo resultado.
