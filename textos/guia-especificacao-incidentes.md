# Da especificação à investigação de incidentes

Dec 23, 2026 · @Serufo

## Visão geral

Um agente de IA consegue escrever código em minutos, mas só chega com segurança à produção quem prepara o caminho inteiro: uma especificação clara antes, verificações automáticas no meio, uma pessoa que aprova e um jeito rápido de investigar quando algo dá errado. Este documento percorre esse caminho em 8 etapas, cada uma com o que fazer, as ferramentas atuais e os cuidados que mais importam.

A ideia central é simples: **o agente acelera, mas a especificação, os testes e a aprovação humana continuam sendo as travas**. Cada etapa produz um artefato que alimenta a próxima, e a etapa 8 devolve o aprendizado para a etapa 1.

*Diagram: O agente acelera, mas só uma pessoa libera a produção (fluxo de ponta a ponta · 8 etapas e 1 trava humana)*

01 Especificação · e arquitetura · Critérios e ADRs\
02 Agente de IA · Código, testes · e pull request\
03 Docker e · Docker Hub · Imagem verificada\
04 Cloud, K8s · e banco · Infra em código\
05 GitHub · Actions e CI/CD · Testes e varreduras\
06 Revisão e · aprovação humana · Duas pessoas aprovam\
07 Deploy em · produção · Canário e chave\
08 Investigação · de incidentes · Hipóteses e lições\
tudo verde\
aprovado\
as lições do pós-incidente voltam para a etapa 01

O caminho segue a seta: o agente só entra na etapa 02, o pipeline verifica sem exceções, e nada chega à produção sem a aprovação da etapa 06.

### O exemplo que atravessa as 8 etapas

Uma clínica fictícia, a **Clínica Horizonte**, quer reaproveitar horários cancelados. Hoje, quando um paciente desmarca, o horário fica vazio. A nova função, chamada **Lista de espera**, oferece a vaga ao próximo paciente da fila por mensagem, e ele tem 30 minutos para aceitar.

A função parece pequena, mas toca em tudo o que importa num sistema de saúde: dados pessoais sensíveis (LGPD), uma fila que não pode furar, um banco de dados com milhares de agendamentos e um pico de uso toda segunda-feira às 7h, quando a recepção abre. Em cada etapa, um quadro “Na Clínica Horizonte” mostra como o exemplo avança.

| Etapa | O que entrega | Quem decide |
| --- | --- | --- |
| 01 Especificação e arquitetura | Especificação, critérios de aceite, decisões registradas | Equipe e dona do produto |
| 02 Agente de IA | Código, testes e um pull request | Agente executa, pessoa orienta |
| 03 Docker e Docker Hub | Imagem versionada, assinada e verificada | Pipeline |
| 04 Cloud, Kubernetes e banco | Ambiente declarado em código e migração de dados | Equipe de plataforma |
| 05 GitHub Actions e CI/CD | Testes, varreduras e build automáticos a cada mudança | Pipeline |
| 06 Revisão e aprovação humana | Revisão do código e liberação para produção | Pessoas responsáveis |
| 07 Deploy em produção | Liberação gradual com volta automática | Métricas e pessoa de plantão |
| 08 Investigação de incidentes | Diagnóstico, correção e lições aprendidas | Pessoa de plantão, com a IA ajudando |

## 01 Especificação técnica e arquitetura

A especificação é o contrato que o agente vai cumprir: quanto mais clara ela for, menos o agente precisa adivinhar. Esse é o princípio do **desenvolvimento orientado por especificação** (*spec-driven development*), em que a especificação passa a ser a fonte da verdade e o código é derivado dela ou verificado contra ela ([Piskala, 2026](https://arxiv.org/html/2602.00180)).

O mesmo relatório descreve três níveis de rigor. Para sistemas que vão durar, o ponto de equilíbrio é o nível em que a especificação é mantida junto com o código e os testes garantem que os dois não se afastem.

| Nível | Como funciona | Quando usar |
| --- | --- | --- |
| Especificação primeiro | Guia a primeira versão e pode ficar desatualizada depois | Protótipos |
| Especificação ancorada | Mantida junto do código; testes impedem que se afastem | A maioria dos sistemas em produção |
| Especificação como fonte | Só a especificação é editada; o código é regenerado | Raro, só com geração muito confiável |

### O que uma boa especificação contém

1. **O quê e por quê:** o problema, quem usa e o resultado esperado, sem detalhes de implementação.
2. **Critérios de aceite:** frases verificáveis, de preferência no formato “Dado / Quando / Então”, que viram testes.
3. **Casos de borda:** o que acontece quando algo falha, demora ou chega duplicado.
4. **Requisitos não funcionais:** tempo de resposta, disponibilidade, privacidade, auditoria.
5. **Contratos de interface:** a API descrita em OpenAPI, os eventos e o modelo de dados.
6. **Plano técnico:** a arquitetura, as dependências e as restrições (“não usar serviço X”, “dados ficam no Brasil”).

### Arquitetura em quatro níveis de zoom

O **modelo C4**, criado por Simon Brown, organiza os diagramas em quatro níveis: contexto do sistema, contêineres, componentes e código ([c4model.com](https://c4model.com/)). Para orientar um agente, os dois primeiros níveis costumam bastar: quem conversa com o sistema e quais peças executáveis existem (API, banco, fila, serviço de mensagens).

As decisões importantes vão para **registros de decisão de arquitetura** (ADRs): documentos curtos, numerados, com contexto, alternativas e consequências. Uma decisão aceita não é editada; se mudar, um novo ADR substitui o anterior ([Martin Fowler](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html)). Para o agente, os ADRs explicam por que o sistema é como é, e evitam que ele “conserte” algo que foi decidido de propósito.

### Cuidados na saúde

- **LGPD:** dados de saúde são dados pessoais sensíveis. A especificação deve dizer quais dados entram, quem pode vê-los, por quanto tempo ficam guardados e o que vai para os registros (logs).
- **Regulação:** se o software tiver finalidade clínica, como apoio a diagnóstico ou tratamento, ele pode ser um software como dispositivo médico pela RDC Anvisa 657/2022. Softwares usados só para gestão administrativa e financeira ficam fora dessa definição ([Mattos Filho](https://www.mattosfilho.com.br/unico/marco-regulatorio-softwares/)). Vale registrar essa análise num ADR logo no início.

> **Na Clínica Horizonte.** A especificação da Lista de espera tem 12 critérios de aceite. Exemplo: “Dado que um horário foi cancelado com mais de 2 horas de antecedência, quando houver pacientes na fila daquela especialidade, então o primeiro da fila recebe a oferta e tem 30 minutos para aceitar; sem resposta, a oferta passa ao próximo.” Os requisitos não funcionais incluem resposta da API em até 300 ms no pico de segunda-feira e nenhum dado clínico nas mensagens (só data, hora e especialidade). O ADR-007 registra que a função é administrativa, sem finalidade clínica, e o ADR-008 escolhe PostgreSQL gerenciado com a fila guardada numa tabela própria.

## 02 Agente de IA

O agente de codificação transforma a especificação em código, testes e um pull request, mas só entrega bem quando tem três coisas: o contexto que não está no código, um teste para rodar e regras que ele não consegue quebrar. A documentação do Claude Code resume isso como “conte ao agente o que ele não vê, dê a ele uma verificação para rodar e imponha as regras que não podem ter exceção” ([Anthropic](https://code.claude.com/docs/en/best-practices.md)).

### 1. Contexto: o AGENTS.md

O **AGENTS.md** é um formato aberto, um “README para agentes”, com o que você diria a um colega novo: como rodar o projeto, como testar, convenções de código e cuidados de segurança. Mais de 60 mil projetos abertos usam o formato, hoje mantido pela Agentic AI Foundation, da Linux Foundation, e lido por ferramentas como Codex, Cursor, Gemini CLI e o agente do GitHub Copilot ([agents.md](https://agents.md/)). O Claude Code lê o seu próprio CLAUDE.md e também consegue importar o AGENTS.md.

A regra de ouro é escrever só o que o agente não descobriria lendo o código: o comando exato dos testes, a variável de ambiente que os testes de integração pedem, o arquivo que nunca deve ser lido. Um arquivo longo dilui a atenção em toda tarefa.

### 2. Verificação: o agente precisa de um teste

Sem um teste para rodar, o agente para quando o trabalho *parece* pronto, e você vira o conjunto de testes. Por isso, os critérios de aceite da etapa 01 devem virar testes antes ou junto com o código. Peça evidências: o comando que ele rodou e a saída, não só “todos os testes passaram” ([Anthropic](https://code.claude.com/docs/en/best-practices.md)).

Uma boa prática é pedir a um segundo agente que revise a mudança **contra a especificação**, conferindo se cada requisito foi feito e se cada caso de borda tem teste, ignorando questões de estilo.

### 3. Regras que não dependem da boa vontade do modelo

Uma instrução no AGENTS.md é seguida quase sempre, mas “quase” não basta para o que nunca pode acontecer. Para isso existem controles **determinísticos**, que a ferramenta aplica independentemente do que o modelo decidir: ganchos (*hooks*) que bloqueiam o fim da tarefa enquanto os testes falham, regras de negação, ambiente isolado (*sandbox*) e o próprio CI.

O agente de nuvem do GitHub Copilot mostra como isso fica na prática ([GitHub Docs](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations)):

- só escreve num único ramo (`copilot/...`) e respeita as proteções de ramo;
- não pode aprovar nem fazer merge do próprio pull request, e quem pediu o trabalho não pode ser quem aprova;
- tem acesso à internet restrito por um firewall;
- os workflows do GitHub Actions só rodam depois que uma pessoa com permissão de escrita clica em “Approve and run workflows”.

### 4. Segurança de agentes

O OWASP publicou em dezembro de 2025 um Top 10 de riscos específicos para aplicações com agentes ([OWASP GenAI](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)). Na prática, para um agente de codificação, os cuidados mais importantes são:

- tratar como suspeito todo texto que o agente lê (issues, páginas, logs), porque ele pode trazer instruções escondidas;
- dar ao agente o mínimo de permissões e nenhuma credencial de produção;
- não deixar o agente instalar dependências sem revisão;
- nunca usar dados reais de pacientes no ambiente do agente: use dados sintéticos.

> **Na Clínica Horizonte.** A equipe abre uma issue com o link da especificação e atribui ao agente. O AGENTS.md do repositório diz como subir o PostgreSQL local com dados sintéticos, qual comando roda os testes e que nenhum log pode conter nome ou telefone de paciente. O agente gera a tabela `fila_espera`, o endpoint `POST /cancelamentos`, o processo que envia as ofertas e 38 testes, sendo um para cada critério de aceite. Um gancho impede que ele encerre a tarefa enquanto algum teste falhar. Ao final, ele abre um pull request em rascunho com o resumo do que fez e a saída dos testes. O agente não tem acesso à nuvem nem aos dados reais.

## 03 Docker e Docker Hub

O Docker empacota o código do agente com tudo o que ele precisa para rodar numa **imagem**, e essa mesma imagem passa por teste, homologação e produção sem ser reconstruída. É isso que acaba com o “na minha máquina funciona” e dá a todas as etapas seguintes um artefato único para testar, aprovar e, se preciso, voltar atrás.

### Boas práticas para o Dockerfile

A documentação do Docker destaca estas práticas ([Docker Docs](https://docs.docker.com/build/building/best-practices.md)):

1. **Build em vários estágios** (*multi-stage*): um estágio compila e roda os testes; o estágio final leva só o necessário para executar. A imagem fica menor e com menos peças vulneráveis.
2. **Imagem base mínima e confiável**, fixada pelo *digest* (o identificador único da imagem), porque uma etiqueta como `:latest` pode mudar sem aviso.
3. **Reconstruir com frequência** para receber correções de segurança da imagem base.
4. **Usar `.dockerignore`** para deixar fora do build arquivos irrelevantes ou sensíveis, como `.env`.
5. **Não instalar pacotes desnecessários** e **rodar como usuário sem privilégios** (instrução `USER`).
6. **Contêineres descartáveis**: qualquer contêiner pode ser destruído e recriado sem perda, porque o estado fica no banco de dados.

### Imagens reforçadas e varredura de vulnerabilidades

Desde 17 de dezembro de 2025, o catálogo de **Docker Hardened Images** é gratuito e aberto (licença Apache 2.0): mais de 1.000 imagens base mínimas, cada uma com lista de componentes (SBOM) e prova de origem no nível 3 do SLSA ([Docker](https://www.docker.com/press-release/docker-makes-hardened-images-free-open-and-transparent-for-everyone/)). Para um sistema de saúde, começar de uma base dessas reduz o trabalho de corrigir vulnerabilidades herdadas.

O **Docker Scout** analisa a imagem, lista os pacotes e as vulnerabilidades conhecidas (CVEs), sugere correções, como atualizar a imagem base, e avalia políticas da organização, por exemplo “nada roda como root” ([Docker Docs](https://docs.docker.com/scout/quickstart.md)). O comando `docker scout cves` pode rodar no pipeline e barrar a imagem se houver falha crítica.

### Docker Hub como registro

O Docker Hub guarda e distribui as imagens. Três cuidados práticos:

- **Repositório privado** para imagens de sistemas internos, mesmo que não contenham dados.
- **Autenticação no CI:** sem login, o limite é de 100 downloads a cada 6 horas por endereço IP; com uma conta pessoal gratuita, 200. Como os servidores de CI compartilham IPs, a própria Docker recomenda autenticar com um token de acesso ([Docker Docs](https://docs.docker.com/docker-hub/usage/pulls.md)).
- **Etiquetas imutáveis:** marque cada imagem com o identificador do commit (por exemplo `agenda-api:3f9c2a1`), nunca só com `latest`. Assim, a etapa 08 sabe exatamente qual código estava rodando.

Outros registros, como GitHub Container Registry, Amazon ECR ou Google Artifact Registry, seguem os mesmos princípios.

> **Na Clínica Horizonte.** O Dockerfile tem dois estágios: o primeiro instala as dependências e roda os 38 testes; o segundo parte de uma imagem Python reforçada, copia só o código e roda como usuário `app`. A imagem final cai de 1,1 GB para 140 MB. O Docker Scout aponta uma biblioteca de leitura de datas com vulnerabilidade alta; o agente atualiza a versão no mesmo pull request. A imagem vai para o repositório privado `horizonte/agenda-api` com a etiqueta do commit.

## 04 Cloud, Kubernetes e banco de dados

A imagem precisa de um lugar para rodar, e esse lugar deve ser descrito em código, não montado à mão. Na nuvem, o Kubernetes mantém o número certo de cópias da aplicação no ar, troca versões sem desligar o serviço e reinicia o que travar. O banco de dados, por outro lado, guarda o estado e é a parte mais difícil de mudar com segurança.

### Infraestrutura como código

Rede, cluster, banco e permissões ficam em arquivos versionados (Terraform, OpenTofu, Pulumi ou o equivalente do provedor). Isso tem três vantagens: cada mudança passa pela mesma revisão que o código, os ambientes de homologação e produção ficam iguais, e o agente pode propor mudanças de infraestrutura sem nunca ter acesso direto à nuvem.

### Kubernetes: o que precisa estar no manifesto

- **Réplicas e recursos:** pelo menos duas cópias, com limites de memória e CPU declarados.
- **Sondas de saúde:** a sonda de *inicialização* dá tempo para a aplicação subir; a de *prontidão* só envia tráfego quando ela está pronta e a retira de circulação sem reiniciá-la; a de *vivacidade* reinicia um processo travado. A documentação alerta que sondas de vivacidade mal configuradas podem causar falhas em cascata, como reinícios em série sob carga alta. Por isso, a vivacidade deve olhar só a própria aplicação, e a prontidão pode olhar também o banco ([Kubernetes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)).
- **Segredos:** por padrão, os Secrets do Kubernetes ficam sem criptografia no etcd, e base64 é só codificação, não criptografia. As boas práticas oficiais pedem criptografia em repouso, acesso mínimo por papéis (RBAC) e, de preferência, um cofre externo de segredos ([Kubernetes](https://www.kubernetes.io/docs/concepts/security/secrets-good-practices/)). A aplicação nunca deve registrar segredos nos logs.
- **Observabilidade desde o primeiro dia:** métricas, logs estruturados e rastros (*traces*), todos marcados com a versão da imagem. Sem isso, a etapa 08 não tem o que investigar.

### Banco de dados: mudanças sem derrubar o sistema

Prefira um banco **gerenciado** (o provedor cuida de cópias de segurança, réplicas e atualizações) com recuperação para um ponto no tempo ativada. O cuidado maior está nas **migrações**, porque durante o deploy a versão antiga e a nova da aplicação usam o mesmo banco ao mesmo tempo.

O padrão **expandir e contrair** (*parallel change*) resolve isso em três fases ([Danilo Sato, martinfowler.com](https://www.martinfowler.com/bliki/ParallelChange.html)):

1. **Expandir:** acrescentar o novo (coluna, tabela, índice) sem remover o antigo, de modo que as duas versões funcionem.
2. **Migrar:** mover os dados e os usos aos poucos para o novo formato.
3. **Contrair:** remover o antigo só depois que nada mais o usa, num deploy separado.

No PostgreSQL, um `CREATE INDEX` comum bloqueia escritas na tabela enquanto o índice é criado. Com `CREATE INDEX CONCURRENTLY`, leituras e escritas continuam, mas o comando demora mais, não pode rodar dentro de uma transação e, se falhar, deixa um índice inválido que precisa ser removido à mão ([Bytebase](https://www.bytebase.com/blog/postgres-create-index-concurrently/)). Esse é o tipo de detalhe que o agente erra se ninguém pedir, e que vale incluir no AGENTS.md.

> **Na Clínica Horizonte.** O cluster e o PostgreSQL gerenciado estão descritos em OpenTofu. A API roda com 3 réplicas, sonda de prontidão em `/readyz` (que testa o banco) e de vivacidade em `/healthz` (que não testa). A senha do banco vem de um cofre externo. A migração da Lista de espera é só de expansão: cria a tabela `fila_espera` e um índice por especialidade e data, sem mexer na tabela `agendamentos`. Guarde este detalhe: o índice composto que a consulta de ofertas vai precisar ficou de fora, e isso volta na etapa 08.

## 05 GitHub Actions e CI/CD

O pipeline de integração e entrega contínuas (CI/CD) é o juiz imparcial do processo: ele roda as mesmas verificações para o código de uma pessoa e para o código do agente, a cada mudança, e nada segue adiante sem passar. Quando o agente escreve muito código rápido, o CI é o que impede que a velocidade vire risco.

### O que o pipeline verifica, em ordem

1. **Qualidade básica:** formatação, análise estática e checagem de tipos.
2. **Testes:** unitários, de integração com um banco temporário e os testes que vieram dos critérios de aceite.
3. **Segurança:** varredura de dependências, de segredos esquecidos no código e da imagem (Docker Scout ou similar).
4. **Migração:** aplicar a migração numa cópia do banco e medir quanto tempo leva e que bloqueios causa.
5. **Build e assinatura:** construir a imagem, publicar com a etiqueta do commit e gerar a atestação de origem.
6. **Homologação:** subir a imagem num ambiente igual ao de produção e rodar testes de fumaça e de carga.

### Cinco regras de segurança para o GitHub Actions

A referência de uso seguro do GitHub recomenda ([GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use.md)):

- **Fixar ações de terceiros pelo SHA completo do commit**, não pela etiqueta, porque uma etiqueta pode ser movida por quem invadir o repositório da ação.
- **Dar ao `GITHUB_TOKEN` o mínimo de permissões**, com leitura por padrão e escrita só no job que precisa.
- **Evitar injeção de comandos:** nunca colocar diretamente num script valores que vêm de fora, como o título de um pull request. Isso vale em dobro quando quem escreve o título é um agente que leu uma issue.
- **Cuidado com `pull_request_target` e `workflow_run`**, que rodam com permissões elevadas e acesso a segredos.
- **Proteger segredos com ambientes** que exigem aprovação (voltamos a isso na etapa 06).

Para chegar à nuvem, use **OpenID Connect (OIDC)** em vez de chaves guardadas no GitHub. A nuvem emite um token válido só para aquele job e confere de qual repositório, ramo e ambiente ele veio ([GitHub Docs](https://docs.github.com/en/actions/concepts/security/openid-connect)). Se o repositório for comprometido, não há chave permanente para roubar.

Por fim, as **atestações de artefato** do GitHub assinam criptograficamente a origem da imagem: qual workflow, repositório, commit e evento a produziram. Sozinhas, elas atingem o nível 2 do SLSA; com o build num workflow reutilizável isolado, o nível 3. O cluster pode verificar com `gh attestation verify` antes de aceitar a imagem ([GitHub Docs](https://docs.github.com/en/actions/concepts/security/artifact-attestations.md)).

### Um esqueleto de workflow

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  testes:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:17
    steps:
      - uses: actions/checkout@<sha-completo>
      - run: make lint typecheck test
      - run: make migrar-copia-e-medir
  imagem:
    needs: testes
    if: github.ref == 'refs/heads/main'
    permissions:
      contents: read
      id-token: write        # OIDC e atestação
      attestations: write
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<sha-completo>
      - run: docker build -t horizonte/agenda-api:${{ github.sha }} .
      - run: docker scout cves --exit-code --only-severity critical,high horizonte/agenda-api:${{ github.sha }}
      # push para o Docker Hub e geração da atestação de origem
```

> **Na Clínica Horizonte.** O pull request do agente dispara o pipeline: os 38 testes passam, a varredura não acha segredos e a migração roda na cópia do banco em 4 segundos, sem bloquear escritas. Na homologação, o teste de carga simula 50 cancelamentos por minuto e a API responde em 180 ms. Tudo verde. O detalhe: a cópia do banco usada na homologação tem 5 mil agendamentos, e a produção tem 2,4 milhões.

## 06 Revisão e aprovação humana

A aprovação humana é a trava que não pode ser burlada: o agente propõe, o pipeline verifica e uma pessoa responsável decide. Ela existe porque testes só provam que o código cumpre a especificação, não que a especificação está certa, e porque alguém precisa responder pela mudança.

O relatório DORA 2025, com quase 5 mil profissionais, mostra por que isso importa: 90% já usam IA no desenvolvimento, mas só 24% confiam muito nela, e a IA funciona como um multiplicador, que amplia tanto a eficiência de equipes organizadas quanto as fraquezas das desorganizadas ([Google, DORA 2025](https://blog.google/technology/developers/dora-report-2025/)).

### Duas aprovações diferentes

| Momento | O que a pessoa aprova | Como o GitHub garante |
| --- | --- | --- |
| Revisão do pull request | O código entra no ramo principal | Regras de proteção ou *rulesets* com aprovação obrigatória e revisão dos donos do código (CODEOWNERS) |
| Liberação para produção | A imagem já testada vai para os pacientes | Ambiente `producao` com revisores obrigatórios e bloqueio de autoaprovação |

No GitHub, o arquivo **CODEOWNERS** liga pastas e arquivos aos responsáveis, que são chamados automaticamente para revisar, e a regra “Require review from Code Owners” impede o merge sem eles. Convém proteger o próprio CODEOWNERS com um dono ([GitHub Docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)).

Os **ambientes** de deploy aceitam até seis revisores obrigatórios, podem impedir que quem iniciou o deploy o aprove e só entregam os segredos do ambiente depois da aprovação ([GitHub Docs](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)). Somado às regras do agente do Copilot (etapa 02), isso garante que o agente nunca aprova o que ele mesmo escreveu.

### O que a pessoa deve olhar

Revisar código de agente pede um olhar diferente: o código costuma estar limpo e bem testado, e por isso é fácil aprovar sem pensar. O risco está no que ninguém pediu ou no que ninguém testou.

- [ ] Cada critério de aceite tem um teste, e os testes verificam o comportamento, não só que o código roda.
- [ ] O agente não mudou nada fora do escopo (dependências, permissões, configuração de CI).
- [ ] Nenhum dado pessoal ou de saúde aparece em logs, mensagens ou respostas de erro.
- [ ] A migração é só de expansão e foi medida num volume parecido com o de produção.
- [ ] Existe plano de volta: a versão anterior funciona com o banco novo, e há uma chave para desligar a função.
- [ ] As métricas e alertas da nova função existem antes do deploy.

O revisor não precisa ler cada linha com a mesma atenção. Vale pedir ao agente um resumo das decisões que ele tomou e das partes de maior risco, e concentrar a leitura ali.

> **Na Clínica Horizonte.** O pull request recebe duas aprovações: da desenvolvedora responsável pela agenda (dona do código) e do encarregado de dados, que confere se as mensagens não levam informação clínica. A revisora pede uma mudança: a função deve nascer desligada, atrás de uma chave (*feature flag*). O agente faz o ajuste em minutos. Na liberação, o coordenador de TI aprova o ambiente `producao`. O item “migração medida num volume parecido com o de produção” é marcado com base no teste de homologação, que tinha 5 mil agendamentos. Ninguém percebe a diferença de escala.

## 07 Deploy em produção

Um bom deploy não é um momento de coragem, é uma sequência de passos pequenos em que cada um pode ser desfeito. Três ideias fazem isso funcionar: separar **implantar** (o código está no ar) de **liberar** (as pessoas usam a função), expor a mudança aos poucos e deixar que as métricas decidam se ela avança.

### Liberação canário

O livro de SRE do Google define o canário como “uma implantação parcial e por tempo limitado de uma mudança, seguida de avaliação”. As recomendações principais ([Google SRE Workbook](https://sre.google/workbook/canarying-releases/)):

- **Comece pequeno:** o estrago é proporcional ao tráfego exposto. Uma taxa de erro de 20% num canário de 5% acrescenta só cerca de 1% ao total.
- **Compare canário e controle separadamente**, porque a média geral pode esconder um canário com problema.
- **Use poucas métricas e que reflitam o usuário**, como taxa de erro e latência (no máximo uma dúzia).
- **Rode tempo suficiente** para uma amostra representativa, e um canário de cada vez.

No Kubernetes, o **Argo Rollouts** automatiza isso: move o tráfego em degraus (5%, 25%, 50%, 100%), consulta métricas no Prometheus ou em outras fontes a cada degrau e promove ou desfaz a versão automaticamente, com opção de exigir decisão humana ([Argo Rollouts](https://argoproj.github.io/rollouts)). Flagger e os recursos nativos dos provedores de nuvem fazem o mesmo papel.

### Chaves de funcionalidade

Com uma **chave de funcionalidade** (*feature flag*), o código novo vai para produção desligado e é ligado depois, para um grupo pequeno e, se tudo correr bem, para todos. Desligar a chave é mais rápido do que qualquer rollback. O **OpenFeature**, projeto em incubação na CNCF desde dezembro de 2023, oferece uma interface padrão para usar chaves com qualquer ferramenta, sem ficar preso a um fornecedor ([CNCF](https://www.cncf.io/blog/2023/12/19/openfeature-becomes-a-cncf-incubating-project/)).

### Lista do dia do deploy

1. Deploy em horário de baixo movimento e com alguém de plantão, nunca na sexta à tarde.
2. Migração de expansão primeiro, em passo separado, conferindo bloqueios e duração.
3. Canário com análise automática; função nova ainda desligada.
4. Ligação gradual da chave: equipe interna, depois uma unidade, depois todos.
5. Painel com as métricas da função e alertas que apontam para o manual de resposta (*runbook*).
6. Registro do deploy no sistema de observabilidade, com a versão e o commit, para correlacionar depois.

> **Na Clínica Horizonte.** O deploy acontece numa quinta-feira às 14h. A migração roda em 6 segundos. O canário passa pelos degraus de 5% a 100% em 40 minutos, sem aumento de erros ou latência, porque a Lista de espera ainda está desligada. Na sexta, a chave é ligada para a recepção de uma unidade, com poucos cancelamentos e nenhum problema. Na sexta à tarde, a coordenação pede para ligar para todas as unidades a tempo da segunda-feira. A chave é ligada para 100%.

## 08 Investigação de incidentes com IA

Quando algo quebra em produção, a IA é mais útil como investigadora do que como executora: ela cruza em minutos métricas, logs, rastros e o histórico de deploys, levanta hipóteses com evidências e propõe a mitigação, enquanto a pessoa de plantão decide o que fazer. Essa divisão reduz o tempo de diagnóstico sem entregar o controle da produção a um modelo que pode errar.

### Como os agentes de investigação trabalham

As ferramentas chegaram à produção entre o fim de 2025 e 2026. O **AWS DevOps Agent**, disponível para todos desde 31 de março de 2026, investiga incidentes cruzando telemetria, código e dados de deploy, inclusive em Azure e servidores próprios ([AWS](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available)). O **Bits AI SRE**, da Datadog, trabalha como uma equipe de SREs: forma hipóteses, testa cada uma com consultas específicas aos logs, rastros e métricas, descarta as que não se sustentam e aprofunda as que se sustentam ([Datadog](https://www.datadoghq.com/blog/building-bits-ai-sre.md)).

Os engenheiros da Datadog relatam duas lições que valem para qualquer equipe, com ou sem ferramenta comercial:

- **Mais dados podem atrapalhar.** Uma versão inicial lia tudo e resumia, e sinais suspeitos mas irrelevantes a levaram à causa errada. A versão nova raciocina sobre relações de causa e efeito.
- **Não parar na primeira resposta plausível.** Num caso de contêineres reiniciando, a primeira resposta foi “falta de memória”; a causa real eram requisições anormalmente grandes que causavam a falta de memória.

### Pré-requisitos: sem dados, a IA chuta

- **Telemetria correlacionável:** o OpenTelemetry padroniza rastros, métricas e logs ([OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/index.md)). Cada sinal deve carregar a versão da imagem e o identificador da requisição.
- **Marcadores de mudança:** todo deploy, migração e mudança de chave registrada com horário. A maioria dos incidentes começa com uma mudança.
- **Manuais de resposta escritos**, que o agente pode ler e seguir como roteiro.
- **Logs sem dados de pacientes.** O agente de investigação lê os logs; se eles tiverem dados sensíveis, a investigação vira um vazamento.

### Regras para usar IA na investigação

1. **Acesso só de leitura** por padrão. Ações como desligar uma chave ou desfazer um deploy são propostas pela IA e executadas pela pessoa de plantão.
2. **Toda hipótese vem com evidência:** o gráfico, a consulta ou o trecho de log que a sustenta, e o que a contradiria.
3. **Logs são texto não confiável.** Uma mensagem de erro pode conter instruções escritas por um atacante; o agente não deve obedecê-las.
4. **Mitigar antes de entender tudo.** Primeiro estancar o impacto (desligar a chave, voltar a versão), depois investigar com calma.

### Do incidente ao aprendizado

O livro de SRE do Google recomenda definir antes quais eventos exigem um **pós-incidente sem culpados** (*blameless postmortem*): degradação visível ao usuário acima de um limite, perda de dados, intervenção de plantão como um rollback, tempo de resolução alto ou falha do monitoramento. O documento traz linha do tempo, impacto, ações tomadas, causas e ações de prevenção, e parte do princípio de que todos agiram de boa-fé com a informação que tinham. “Escrever um pós-incidente não é punição, é uma oportunidade de aprendizado para toda a empresa” ([Google SRE](https://sre.google/sre-book/postmortem-culture/)). A IA ajuda a montar o rascunho da linha do tempo; as conclusões e as ações são da equipe.

### Na Clínica Horizonte: a segunda-feira

| Hora | O que aconteceu |
| --- | --- |
| Sex 17h05 | A chave da Lista de espera é ligada para 100% das unidades |
| Seg 7h00 | A recepção abre; cancelamentos sobem para 40 por minuto, como em toda segunda |
| Seg 7h12 | Alerta: latência da API de agenda em 4,8 s (normal: 220 ms); agendamentos novos também ficam lentos |
| Seg 7h14 | O agente de investigação recebe o alerta e começa a análise, com acesso só de leitura |
| Seg 7h22 | O agente entrega três hipóteses com evidências e recomenda desligar a chave |
| Seg 7h31 | A pessoa de plantão confere as evidências e desliga a chave |
| Seg 7h34 | Latência volta a 230 ms; a recepção é avisada |
| Seg 10h00 | Índice criado com `CREATE INDEX CONCURRENTLY`, em 12 minutos, sem bloquear a agenda |
| Ter 9h00 | A chave é religada aos poucos; latência estável em 210 ms |

As três hipóteses do agente, como ele as apresentou:

1. **Pico normal de segunda-feira (descartada).** Na segunda anterior, o mesmo volume de cancelamentos deu latência de 220 ms.
2. **Código novo do deploy de quinta (descartada).** O canário de quinta não mostrou degradação, e a latência só subiu com a chave ligada e o volume alto.
3. **Consulta da Lista de espera sem índice (sustentada).** Os rastros mostram que 71% do tempo do banco vem de uma consulta do processo de ofertas que busca horários livres na tabela `agendamentos` por especialidade, data e situação. O plano de execução indica leitura completa dos 2,4 milhões de linhas a cada cancelamento, o que esgota as conexões do banco e deixa a agenda inteira lenta. Na homologação, com 5 mil linhas, a mesma consulta levava 3 ms.

O pós-incidente, sem culpados, registra que nenhuma etapa falhou sozinha: a especificação não pedia teste em volume real, a homologação tinha dados demais de pequenos, e a revisão confiou no teste de carga. As ações voltam para o início do ciclo:

- [ ] **Etapa 01:** acrescentar à especificação o volume de dados esperado e um requisito de desempenho com esse volume.
- [ ] **Etapa 02:** incluir no AGENTS.md a regra “toda consulta nova em tabela grande precisa de plano de execução revisado”.
- [ ] **Etapa 05:** homologação com volume realista de dados sintéticos e verificação automática de leituras completas em tabelas grandes.
- [ ] **Etapa 06:** mudar o item da lista de revisão para “migração e consultas medidas com volume de produção”.
- [ ] **Etapa 07:** ligar chaves em degraus também no tempo, passando por um pico de uso real antes de chegar a 100%.

## Checklist de ponta a ponta

Uma linha por etapa, para usar como lista de verificação antes de cada entrega com agente de IA.

- [ ] **01** A especificação tem critérios de aceite verificáveis, requisitos não funcionais com o volume real de dados e ADRs para as decisões importantes, incluindo LGPD e regulação.
- [ ] **02** O agente tem AGENTS.md, testes para rodar, regras impostas pela ferramenta e nenhum acesso a produção ou a dados reais.
- [ ] **03** A imagem é mínima, roda sem privilégios, passou pela varredura e tem a etiqueta do commit.
- [ ] **04** A infraestrutura está em código, as sondas estão certas, os segredos estão num cofre e a migração é só de expansão.
- [ ] **05** O pipeline usa ações fixadas por SHA, OIDC, permissões mínimas e atestação de origem.
- [ ] **06** Duas pessoas diferentes do autor aprovam: uma o código, outra a liberação.
- [ ] **07** O deploy é canário com análise automática, e a função nasce desligada atrás de uma chave.
- [ ] **08** A telemetria está correlacionada, a IA investiga só com leitura, e cada incidente gera um pós-incidente que volta para a etapa 01.

## Fontes

Páginas consultadas em 23 de dezembro de 2026.

- Piskala, D. B. [Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants](https://arxiv.org/html/2602.00180). arXiv, jan. 2026.
- Brown, S. [The C4 model for visualising software architecture](https://c4model.com/).
- Fowler, M. [Architecture Decision Record](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html).
- Mattos Filho. [Marco regulatório de softwares médicos entra em vigor](https://www.mattosfilho.com.br/unico/marco-regulatorio-softwares/) (RDC Anvisa 657/2022).
- Anthropic. [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices.md).
- [AGENTS.md](https://agents.md/), formato aberto para instruções de agentes.
- GitHub. [Risks and mitigations for GitHub Copilot cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations).
- OWASP GenAI Security Project. [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Dez. 2025.
- Docker. [Building best practices](https://docs.docker.com/build/building/best-practices.md).
- Docker. [Docker makes hardened images free, open and transparent for everyone](https://www.docker.com/press-release/docker-makes-hardened-images-free-open-and-transparent-for-everyone/). Dez. 2025.
- Docker. [Docker Scout quickstart](https://docs.docker.com/scout/quickstart.md).
- Docker. [Docker Hub pull usage and limits](https://docs.docker.com/docker-hub/usage/pulls.md).
- Kubernetes. [Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/).
- Kubernetes. [Good practices for Kubernetes Secrets](https://www.kubernetes.io/docs/concepts/security/secrets-good-practices/).
- Sato, D. [Parallel Change](https://www.martinfowler.com/bliki/ParallelChange.html). martinfowler.com.
- Bytebase. [How to use Postgres CREATE INDEX CONCURRENTLY](https://www.bytebase.com/blog/postgres-create-index-concurrently/).
- GitHub. [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use.md).
- GitHub. [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect).
- GitHub. [Artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations.md).
- Google. [How are developers using AI? Inside our 2025 DORA report](https://blog.google/technology/developers/dora-report-2025/).
- GitHub. [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
- GitHub. [Deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments).
- Google. [Canarying Releases](https://sre.google/workbook/canarying-releases/). The Site Reliability Workbook, cap. 16.
- [Argo Rollouts](https://argoproj.github.io/rollouts).
- CNCF. [OpenFeature becomes a CNCF incubating project](https://www.cncf.io/blog/2023/12/19/openfeature-becomes-a-cncf-incubating-project/). Dez. 2023.
- AWS. [AWS DevOps Agent is now generally available](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available). Mar. 2026.
- Datadog. [Building Bits AI SRE](https://www.datadoghq.com/blog/building-bits-ai-sre.md). Jan. 2026.
- OpenTelemetry. [Signals](https://opentelemetry.io/docs/concepts/signals/index.md).
- Google. [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/). Site Reliability Engineering, cap. 15.

A Clínica Horizonte, seus números e seu incidente são fictícios, criados para ilustrar o fluxo.
