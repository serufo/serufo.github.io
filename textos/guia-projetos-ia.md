# Como construir projetos de IA do zero: um fluxo em 10 passos

## 1. De onde vem este guia

Tutoriais ensinam a seguir decisões que outra pessoa já tomou. O difícil começa quando a pasta está vazia e ninguém diz qual problema atacar, qual modelo testar, o que guardar e quando parar. Este guia é sobre esse começo.

Ele parte do texto [How I Build AI Projects From Scratch](https://www.marinawyss.com/blog/how-i-build-ai-projects-from-scratch), publicado por Marina Wyss em 22 de setembro de 2026. Marina trabalhou com sistemas de IA e aprendizado de máquina em produção, inclusive na Amazon, e no post refaz do zero um aplicativo dela, o ShelfScanner: a pessoa fotografa uma estante de livraria e recebe sugestões, entre os livros da foto, que combinam com o seu gosto. Ela usa essa reconstrução para mostrar o processo inteiro, da ideia à publicação.

O que você lê aqui não é uma tradução. É um texto próprio, em português, que segue as mesmas etapas do post, acrescenta diagramas e troca a estante de livros por dois exemplos que acompanham o guia do começo ao fim: um da saúde e um de empresa. Onde a ideia é da Marina, eu digo. Onde é comentário meu, também. Vale ler o original, que tem detalhes e números da experiência dela.

@@FLUXO@@

Os dois exemplos que vão aparecer em todas as partes:

- **Saúde: "Minha lista de remédios".** A pessoa fotografa as caixas de remédio que tem em casa e recebe uma lista organizada (nome, concentração, como toma) para levar à próxima consulta. É um problema real: muita gente chega ao consultório sem saber dizer o que usa. O exemplo é inventado e só usa dados sintéticos.
- **Empresa: "Lançador de despesas".** Uma pequena empresa recebe recibos, cupons e notas de fornecedores pelo WhatsApp e alguém digita tudo numa planilha no fim do mês. A ideia é ler esses documentos e preparar o lançamento para uma pessoa conferir.

## 2. Saiba por que você está construindo

Antes de qualquer linha de código, Marina pergunta: para que serve este projeto? Ela separa três motivos, e cada um pede um nível de cuidado diferente.

| Motivo | O que basta | Onde está a armadilha |
|---|---|---|
| Aprender uma técnica | Um projeto pequeno, que pode até ficar feio | Achar que terminou porque o código rodou |
| Mostrar o que sabe (portfólio) | Decisões que você consegue explicar e defender | Entregar algo gerado pela IA que você não entende |
| Ter usuários de verdade | Algo que funciona todo dia, com dados reais | Subestimar suporte, privacidade e custo |

Na saúde, essa pergunta muda tudo. Um projeto para aprender visão computacional pode usar fotos de caixas de remédio compradas para o teste. Um projeto que vai para pacientes de verdade precisa responder a perguntas de privacidade, segurança e, às vezes, de regulação (falo disso na Parte 10).

Na empresa, o mesmo vale. Um protótipo para mostrar ao sócio pode ler dez recibos. Um sistema que alimenta a contabilidade precisa de trilha de conferência, porque um valor errado vira imposto errado.

Marina conta que gestores de contratação com quem conversou valorizam duas coisas num projeto de portfólio: entusiasmo pelo problema e boas decisões. Nenhum dos dois aparece se a IA tomou as decisões por você.

## 3. Comece por um problema, não por uma tecnologia

O erro mais comum é começar pela técnica: "quero fazer algo com agentes" ou "quero usar RAG". Marina inverte a ordem. Primeiro um problema que você conhece de perto, na sua vida, no seu trabalho ou numa comunidade de que participa. Depois, de trás para frente, a tecnologia que resolve.

O problema dela era simples: na livraria, ela só sabia o que comprar quando reconhecia o título. Ela tinha esse problema, então sabia julgar se a solução funcionava.

Dois motivos para escolher assim:

- **Você sabe avaliar o resultado.** Quem já atendeu paciente sabe que a lista de remédios trazida de casa costuma estar incompleta. Quem já fechou o caixa de uma loja sabe quanto tempo se perde digitando recibos.
- **Você não desiste no meio.** Projeto de que você gosta sobrevive à semana chata em que nada funciona.

Uma dica do post que vale repetir: copie o processo, não o projeto. Ninguém precisa de mais um leitor de estantes. Precisa de alguém que saiba ir de um problema vago a um sistema que funciona.

## 4. Delimite antes de construir

A ideia vaga ("ler caixas de remédio") ainda não deixa tomar decisão nenhuma. Delimitar é transformá-la num problema concreto. Marina usa um modelo de escopo que montou ao longo da carreira, com campos para requisitos, dados, modelos, avaliação, infraestrutura, segurança, publicação e monitoramento. No começo quase tudo fica em branco, e tudo bem: você preenche só o que o problema já permite decidir.

Perguntas que ajudam, com as respostas dos dois exemplos:

| Pergunta | Minha lista de remédios | Lançador de despesas |
|---|---|---|
| Quem usa? | Paciente ou cuidador, no celular | Assistente administrativo, no computador |
| Como chegam os dados? | Fotos de caixas, às vezes cartelas soltas | Fotos de cupons, PDFs, prints de WhatsApp |
| O que é sucesso? | Lista que o médico consegue usar, sem remédio inventado | Lançamento correto que a pessoa só confere |
| Quanto tempo de espera aceita? | Alguns segundos | Pode processar em lote à noite |
| Quanto pode custar? | Centavos por uso | Menos do que a hora de quem digita |
| O que nunca pode acontecer? | Inventar um remédio ou trocar a dose | Lançar valor errado sem ninguém ver |

### Precisa mesmo de IA?

Esta é a pergunta que Marina coloca no centro do escopo, e a que mais gente pula. Se um programa comum resolve, o modelo só acrescenta custo e imprevisibilidade.

O exemplo da empresa mostra isso bem. No Brasil, a nota fiscal eletrônica de um fornecedor já vem com um arquivo XML estruturado, com emitente, itens, valores e impostos. Para essas notas, ler o XML é mais barato, mais rápido e mais confiável do que pedir a um modelo de visão que leia o PDF. A IA só entra para o que não tem estrutura: o cupom amassado, o recibo escrito à mão, o print de conversa.

No exemplo da saúde, parte do problema também é software comum. Depois que o modelo lê "losartana 50 mg" na caixa, conferir se esse remédio existe pode ser uma consulta a uma lista oficial de medicamentos, e não outra chamada de IA.

@@DECISAO@@

## 5. Trabalhe com a IA sem terceirizar as decisões

Assistentes de programação escrevem muito código rápido. O risco é deixar que eles decidam a arquitetura, os dados e os modelos, e depois não saber explicar nada. Marina resolve isso com o que se chama de desenvolvimento guiado por especificação (spec-driven development). O GitHub tem um kit aberto com essa ideia, o [Spec Kit](https://github.github.com/spec-kit/).

Como ela organiza o repositório:

1. **O escopo vira arquivo.** O documento de escopo entra no repositório em Markdown, numa pasta de documentação, junto com as decisões.
2. **Regras para o assistente.** Arquivos de orientação dizem como você quer o código: padrões, testes obrigatórios, o que nunca fazer.
3. **Habilidades para tarefas repetidas.** Ela instala instruções prontas para tarefas que se repetem, como configurar o banco de dados.

Depois, cada funcionalidade passa por um ciclo curto:

@@SPEC@@

O ponto central é a revisão. O assistente propõe o que vai mudar, que suposições está fazendo e como vai funcionar. Você lê com olho crítico, pergunta o que não entendeu e só então libera. Se a proposta do Lançador de despesas diz "vou guardar a foto original do recibo para sempre", é nessa hora que você pergunta se precisa mesmo guardar.

Outra regra do post: as decisões ficam em arquivos, não no histórico do chat. Conversa some. Um arquivo `decisoes.md` dizendo "lemos o XML da NF-e e só usamos visão para cupons, porque é mais barato e mais confiável" continua lá daqui a seis meses, para você, para a equipe e para o próximo assistente.

## 6. Prepare a base: dados, chaves e ambientes

Quase todo projeto de IA mexe com dados, então vale decidir cedo onde eles ficam. Marina usa um serviço de banco Postgres com armazenamento de arquivos e um plano gratuito generoso, e gerencia o ambiente Python com o `uv`. As ferramentas mudam de projeto para projeto. O que não muda:

- **Chaves fora do código.** Chaves de API vão num arquivo `.env` listado no `.gitignore`. Uma chave publicada no GitHub é usada por estranhos em minutos.
- **Ambientes separados.** O que você testa não deve mexer nos dados de quem usa.
- **Dados mínimos.** Guarde só o que o sistema precisa.

Esse último item pesa mais na saúde. Pela LGPD, dado referente à saúde é dado pessoal sensível (art. 5º, II), e o tratamento deve se limitar ao mínimo necessário para a finalidade (art. 6º, III). Uma foto da caixa de remédio pode mostrar a etiqueta da farmácia com nome do paciente e do médico. Para desenvolver, use fotos de caixas compradas para o teste ou dados sintéticos, nunca fotos de pacientes.

Marina encontrou um problema que pega muita gente: fotos de celular guardam metadados, inclusive a localização por GPS. No ShelfScanner ela não queria guardar isso. No Minha lista de remédios, a localização da foto é a casa do paciente. Remover metadados no envio é uma linha de código e deve estar na base desde o começo.

## 7. O MVP é um experimento

Para Marina, o produto mínimo viável (MVP) não é uma versão tosca do aplicativo completo. É a menor coisa que responde às perguntas que podem matar o projeto. No caso dela eram duas: um modelo barato consegue ler títulos numa foto comum de estante (lombadas de lado, letra pequena, luz ruim)? E um modelo barato consegue transformar os livros encontrados em boas sugestões? O MVP dela foi um script de linha de comando, sem tela nenhuma.

As perguntas que podem matar os nossos exemplos:

- **Minha lista de remédios:** um modelo de visão acessível lê nome e concentração em caixas reais, com reflexo, embalagem amassada e letras miúdas, sem inventar remédio?
- **Lançador de despesas:** o modelo acha valor, data e fornecedor em cupons de vários formatos, e acerta a categoria de despesa com frequência suficiente para economizar tempo?

@@MVP@@

### Trate como experimento de verdade

Três hábitos do post fazem a diferença:

1. **Registre cada chamada ao modelo.** Qual modelo, qual prompt, o que respondeu, quanto demorou, quanto custou mais ou menos, e se falhou.
2. **Separe as etapas.** Ler a caixa é uma etapa, montar a lista é outra. Separadas, cada uma pode ser avaliada e trocada sem mexer na outra.
3. **Comece com um conjunto pequeno e rotulado.** Marina começou com cinco fotos das estantes dela. Cinco fotos não provam que funciona. Servem para decidir se vale continuar. O que importa é rotular com uma regra fixa: por exemplo, "conta como acerto se nome e concentração estão certos; nome certo e concentração errada é erro".

Para comparar modelos de vários fornecedores com uma interface só, ela usou um roteador de modelos (o OpenRouter).

### O que o experimento ensina

Os resultados da Marina são bons exemplos do que um MVP revela. Os modelos maiores acharam praticamente todos os livros legíveis sem inventar nenhum, e os menores perderam títulos e inventaram livros. O custo dos melhores cabia no orçamento. O tempo de resposta virou problema: algumas leituras levaram de 10 a 12 segundos, com uma meta de uns 15 segundos para a experiência toda. E na etapa de sugestões, um modelo mais barato acertou melhor o gosto dela do que modelos caros, enquanto o modelo que escrevia as explicações mais bonitas foi pior na métrica que ela tinha escolhido antes de testar.

Essa última lição vale ouro: **escolha a métrica antes de olhar os resultados.** Senão você escolhe o modelo cujo texto soa melhor, não o que acerta mais.

Um quadro de como ficaria a comparação no exemplo da saúde (números inventados, só para mostrar o formato):

| Modelo testado | Remédios lidos certos | Remédios inventados | Tempo médio | Custo por foto |
|---|---|---|---|---|
| Modelo grande A | 46 de 48 | 0 | 9 s | R$ 0,04 |
| Modelo pequeno B | 37 de 48 | 3 | 3 s | R$ 0,005 |
| Modelo médio C | 44 de 48 | 0 | 5 s | R$ 0,02 |

Com uma regra fixa de "nenhum remédio inventado", o modelo B sai da disputa, por mais barato e rápido que seja.

## 8. Volte ao escopo com o que aprendeu

Com evidência na mão, Marina reescreveu o escopo e cortou técnicas que pareciam obrigatórias:

- **Sem RAG**, porque não havia problema de busca. Informação extra sobre um livro vem de uma consulta comum a um catálogo.
- **Sem agentes**, porque o fluxo é fixo: ler a estante, conferir os livros, sugerir cinco. Um agente só traria imprevisibilidade. A própria Anthropic faz essa distinção no texto [Building effective agents](https://www.anthropic.com/research/building-effective-agents): fluxos com caminho definido no código são mais previsíveis, e agentes, que decidem o próprio caminho, servem quando não dá para prever os passos.
- **Sem ajuste fino (fine-tuning)**, porque os modelos prontos já eram bons o bastante.

Ela também tirou funcionalidades da primeira versão: login, contas e links de compra. E deixa um aviso que vale para qualquer portfólio: ninguém ganha ponto extra por RAG, vários agentes ou ajuste fino que o problema não pedia.

@@ESCADA@@

Nos nossos exemplos:

- **Minha lista de remédios** não precisa de agente. O fluxo é sempre o mesmo: ler, conferir na lista oficial, montar a lista. Talvez precise de busca (um RAG simples) no futuro, se quiser mostrar a bula ao lado de cada remédio.
- **Lançador de despesas** também é um fluxo fixo. Um agente só faria sentido se, um dia, o sistema tivesse de decidir sozinho entre consultar o fornecedor, pedir outra foto ao funcionário ou abrir um chamado, e mesmo assim com limites claros.

## 9. Construa em fases, o mais arriscado primeiro

Marina divide o trabalho em fases. Cada fase termina com um sistema que funciona de ponta a ponta, com uma peça a mais. As peças possíveis aparecem só quando são necessárias: prompts com versão e um jeito de medir se uma mudança ajudou, comparação contínua de modelos, busca, agentes, a parte de produto (tela, login, envio de arquivos, banco), confiabilidade (registros, erros, custo, tempo) e técnicas avançadas.

A regra de ordem é atacar primeiro o que pode mudar o desenho do sistema. Não adianta caprichar na tela de sugestões antes de provar que as sugestões são boas, nem montar monitoramento para um fluxo que talvez você jogue fora.

@@FASES@@

Ela também põe um prazo aproximado em cada fase, para o projeto não crescer sem fim. A reconstrução do ShelfScanner passou de cem commits. Para a turma que ela orienta, a estimativa é de 10 a 15 horas por semana durante 8 semanas, com umas 6 semanas de construção, e menos da metade do tempo escrevendo código. O resto é estudo: entender embeddings e divisão de texto antes de pedir a um agente que monte um RAG, por exemplo.

Cada mudança fica ligada a uma especificação e a uma lista de tarefas, e cada commit corresponde a uma tarefa. Fica fácil ver o progresso e desfazer o que deu errado.

## 10. Avalie em duas camadas

Um sistema de IA tem dois tipos de "certo", e cada um se testa de um jeito.

@@AVALIACAO@@

### Testes comuns de software

O que tem resposta certa conhecida recebe teste comum. No Minha lista de remédios: a foto perde os metadados de GPS no envio? Um arquivo que não é imagem é recusado? A lista de um paciente nunca aparece para outro? No Lançador de despesas: o XML da nota é lido certo? Um lançamento sem conferência humana nunca vai para a contabilidade?

Marina lembra de testar o fluxo inteiro no navegador, porque peças que funcionam sozinhas não garantem um produto que funciona, e de rodar os testes automaticamente a cada envio de código (ela usa GitHub Actions).

### O conjunto de avaliação da IA

Teste unitário não pega quando uma mudança no prompt faz o modelo perder remédios. Para isso existe o conjunto de avaliação: exemplos rotulados que você roda de novo a cada mudança de modelo, prompt ou pré-processamento, comparando com a última versão confiável.

Marina aumentou o conjunto dela criando versões pioradas das fotos originais (borradas, com reflexo, giradas, em baixa resolução) e juntando fotos de estantes bem diferentes. Uma mudança de configuração que parecia inofensiva foi pega como piora justamente assim. No exemplo da saúde, as versões pioradas seriam a caixa contra a luz da janela, a cartela sem caixa, a foto tremida tirada por alguém com a mão pouco firme.

Para ela, uma mudança só está pronta quando quatro coisas são verdade: você sabe para que ela serve, os testes comuns passam, a avaliação da IA não piorou (quando a mudança afeta a IA) e a documentação descreve o sistema como ele está.

## 11. Monitore e transforme falhas em testes

Depois de publicado, aparecem problemas que nenhum teste previu: fotos estranhas, fornecedor de modelo lento ou fora do ar, falhas que não têm nada a ver com a última mudança. Monitorar não exige estrutura de grande empresa. Exige informação suficiente para saber o que mudou e se isso importa.

O bom é que os registros criados no MVP para comparar modelos já servem de monitoramento: modelo usado, tempo, custo, versão do prompt e falhas. Marina montou um painel simples, e alertas automáticos são um passo seguinte opcional.

@@CICLO@@

O ciclo que fecha o guia: **cada falha vira caso de teste.** Se as caixas de colírio, com letra minúscula, falham sempre, você junta exemplos delas ao conjunto de avaliação, reproduz o erro, corrige e passa a vigiar. No Lançador de despesas, se os cupons de posto de combustível saem sempre com a categoria errada, o mesmo.

Sinais do próprio produto também contam. No ShelfScanner eram as sugestões salvas e os "não é para mim". No Minha lista de remédios poderia ser quantas vezes a pessoa corrige um item. No Lançador de despesas, quantos lançamentos o conferente altera.

E toda otimização precisa de um motivo medido. Marina colocou cache nas consultas ao catálogo porque o tempo de resposta estava alto, não porque "aplicativo de verdade tem cache". Ela quer conseguir explicar cada escolha, e essa é a mesma régua que vale para qualquer projeto.

## 12. Publique, apresente e busque usuários reais

Marina publicou o aplicativo ligando o repositório do GitHub a um serviço de hospedagem que publica sozinho quando os testes passam, e moveu o domínio antigo para a versão nova. Ela é honesta sobre os limites: é um aplicativo web, não nativo de celular, e ela usou mais IA do que usaria num projeto só para aprender.

Três ideias do final do post:

- **Um aplicativo funcionando esconde o raciocínio.** O README que a IA gerou não servia. Ela escreveu outro com as escolhas, as trocas que fez e diagramas da arquitetura. É ali que quem avalia o projeto vê como você pensa.
- **Usuários reais ensinam mais do que qualquer teste.** Algumas dezenas já rendem histórias para entrevista. Centenas ou milhares chegam perto de experiência profissional.
- **Produto com usuários pagantes conta como experiência.** Pode entrar no currículo na parte de experiência, o que ajuda a sair do círculo de "precisa de experiência para ter experiência".

### Antes de colocar um projeto de saúde no mundo

Esta parte é minha, não do post. Um projeto de saúde com usuários reais tem perguntas a mais:

- **É dispositivo médico?** No Brasil, software com finalidade médica (prevenir, diagnosticar, tratar, reabilitar) é regulado pela Anvisa como software como dispositivo médico, pela RDC 657/2022, em vigor desde 1º de julho de 2022. Software só administrativo ou de bem-estar fica de fora. Um organizador de lista de remédios para levar à consulta fica perto da fronteira; se ele começar a sugerir troca de dose ou alertar interações, a conversa muda. Na dúvida, consulte quem entende de regulação antes de publicar.
- **Quem confere?** A lista deve ser apresentada como rascunho para o profissional revisar, nunca como verdade.
- **Que dados ficam?** Volte à Parte 6: mínimo necessário, sem metadados, com consentimento claro.

No Lançador de despesas, a pergunta equivalente é quem responde por um lançamento errado. A resposta saudável é: a pessoa que confere, com o sistema mostrando de onde tirou cada número.

## 13. Resumo e fontes

O fluxo inteiro cabe em oito frases:

1. Comece por um problema que você conhece, não por uma tecnologia.
2. Delimite antes de construir, e pergunte se a IA é mesmo necessária.
3. Decida você, e guarde as decisões em arquivos.
4. Faça do MVP um experimento que responde primeiro às perguntas mais arriscadas.
5. Separe as etapas para avaliar e trocar cada uma.
6. Teste o software e avalie a IA, cada um do seu jeito.
7. Registre tudo e transforme cada falha em caso de teste.
8. Publique, explique o seu raciocínio e busque usuários reais.

E a regra que atravessa o guia: só use RAG, agentes ou ajuste fino quando o problema pedir.

### Fontes

- Marina Wyss, [How I Build AI Projects From Scratch (Steal My Workflow)](https://www.marinawyss.com/blog/how-i-build-ai-projects-from-scratch), 22/09/2026. Base deste guia; os números do ShelfScanner são dela.
- Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), sobre fluxos com caminho fixo e agentes.
- GitHub, [Spec Kit](https://github.github.com/spec-kit/), kit aberto de desenvolvimento guiado por especificação.
- [Lei nº 13.709/2018 (LGPD)](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm), arts. 5º, II, 6º, III e 11.
- Anvisa, [perguntas e respostas sobre a RDC 657/2022](https://www.gov.br/anvisa/pt-br/assuntos/noticias-anvisa/2022/software-como-dispositivo-medico-perguntas-e-respostas/perguntas-respostas-rdc-657-de-2022-v1-01-09-2022.pdf/@@download/file), software como dispositivo médico.

Os exemplos Minha lista de remédios e Lançador de despesas são inventados para este guia, e os números da tabela da Parte 7 também.
