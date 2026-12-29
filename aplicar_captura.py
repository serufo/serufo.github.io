"""Liga os formulários do resumo semanal ao endereço único em assets/captura.js.

Uso: python3 aplicar_captura.py arquivo.html [...]
Idempotente: pode rodar de novo depois de regerar páginas.
- Nas páginas com formulário de e-mail (data-captura), liga /assets/captura.js no <head>.
- Troca o envio direto por data-endpoint pela chamada a capturaEnviar, que usa o
  endereço do Kit definido uma vez só em assets/captura.js (ou o data-endpoint do
  próprio formulário, se houver). Sem endereço, segue abrindo o e-mail como antes.
"""
import sys

SCRIPT = '<script src="/assets/captura.js"></script>'
ANTIGO = "if(f.dataset.endpoint){ f.action=f.dataset.endpoint; f.enctype='application/x-www-form-urlencoded'; return; }"
NOVO = "if(window.capturaEnviar&&window.capturaEnviar(f,e,email,nome)) return;"

def aplicar(texto):
    if 'data-captura' not in texto:
        return texto, False
    if SCRIPT not in texto:
        i = texto.find('</head>')
        if i < 0:
            return texto, False
        texto = texto[:i] + SCRIPT + '\n' + texto[i:]
    texto = texto.replace(ANTIGO, NOVO)
    return texto, True

if __name__ == '__main__':
    for caminho in sys.argv[1:]:
        antes = open(caminho, encoding='utf-8').read()
        depois, _ = aplicar(antes)
        if depois != antes:
            open(caminho, 'w', encoding='utf-8').write(depois)
            print('alterado', caminho)
