# Guia da plataforma corporativa de agentes de IA

Dec 23, 2026 · @Serufo

## Visão geral e roteiro em fases

A plataforma é uma base comum, construída com o time interno, para que qualquer equipe crie e publique agentes de IA com os mesmos padrões de segurança, custo e governança, trocando de modelo ou de fornecedor sem reescrever as aplicações. O guia segue a ordem do trabalho: primeiro a arquitetura de referência, depois os ambientes e o primeiro template, por fim o fluxo de aprovação e o primeiro agente publicado.

O exemplo usado ao longo do texto é uma empresa fictícia, a **Agro Vale**, com 12 unidades industriais e de armazenagem em quatro estados, ERP SAP ECC em migração para S/4HANA, Microsoft 365 com Entra ID e nuvem principal na AWS. O primeiro agente que ela quer publicar é o **Assistente de Manutenção**: responde a técnicos de campo sobre manuais de equipamentos e consulta ordens de manutenção no SAP, sempre com o acesso do próprio técnico.

### Princípios que guiam todas as decisões

1. **Independência de fornecedor:** as aplicações falam com um gateway e com interfaces internas, nunca direto com a API de um provedor de modelo.
2. **Segurança por padrão:** o caminho mais fácil (o template) já vem com identidade, segredos, logs e limites configurados.
3. **Tudo como código:** infraestrutura, políticas, prompts e avaliações vivem em repositórios versionados e passam por revisão.
4. **Custo visível:** cada chamada de modelo carrega o time, a solução e o ambiente de origem.
5. **Publicação com evidência:** nada vai para produção sem avaliação registrada e aprovação das áreas responsáveis.
6. **Time autônomo:** a equipe interna precisa conseguir operar e evoluir a plataforma sem a consultoria.

### Roteiro em fases

| Fase | Período sugerido | Entregas | Critério de saída |
| --- | --- | --- | --- |
| 0. Descoberta | Semanas 1 a 3 | Inventário de casos de uso, fontes de dados, sistemas de identidade e restrições de LGPD; política de uso de IA lida com o jurídico | Lista priorizada de 3 casos de uso e riscos conhecidos |
| 1. Arquitetura de referência | Semanas 3 a 6 | Documento de arquitetura, registros de decisão (ADRs), escolha do gateway e do vector store | Arquitetura aprovada por TI, segurança e negócio |
| 2. Ambientes e primeiro template | Semanas 6 a 12 | Contas dev, homologação e produção com Terraform ou CDK, pipeline de CI/CD, gateway em funcionamento, template de agente com RAG | Um agente de exemplo roda em dev e homologação criado só a partir do template |
| 3. Aprovação e primeiro agente | Semanas 12 a 18 | Fluxo de aprovação, avaliação automatizada, guardrails, painel de custos, Assistente de Manutenção em produção para uma unidade-piloto | Agente publicado pelo fluxo, com relatório de avaliação e aceite do dono do negócio |
| 4. Escala e transferência | Semanas 18 a 26 | Catálogo de agentes, integração SAP ampliada, trilhas de capacitação, rotação do time interno nas tarefas | Time interno publica o segundo agente sem ajuda externa |

Os períodos são uma referência para um time de 4 a 6 pessoas e mudam com o tamanho da empresa e com o estado da migração para o S/4HANA.

## Arquitetura de referência

A arquitetura separa quem usa (canais), quem decide (agentes e orquestração), quem executa (ferramentas e dados) e quem fornece inteligência (modelos), com um gateway de modelos e um gateway de ferramentas no meio. É essa separação que permite trocar um fornecedor mexendo em um ponto só.

*Diagram: Agentes só falam com dois gateways, e é aí que se troca fornecedor (arquitetura de referência · 6 camadas e a plataforma transversal)*

Canais · Teams · portal · app de campo · Copilot Studio\
Borda e identidade · API Gateway com autorizador JWT do Entra ID\
Agentes e orquestração · Python (LangGraph ou Strands) em ECS ou AgentCore Runtime\
Gateway de modelos · nomes lógicos, cotas e fallback\
Gateway de ferramentas · MCP com o token do usuário\
Provedores de modelos · Amazon Bedrock · Azure OpenAI (Foundry) · Modelos abertos em EKS\
Ferramentas e dados · Busca RAG (OpenSearch) · mcp-manutencao-sap → SAP · Consultas ao data lake\
Plataforma transversal · para todas as camadas · Entra ID · Segredos e KMS · Guardrails · OpenTelemetry · Langfuse e painéis · Trilha de auditoria · Cotas e custos · Catálogo de agentes · Fluxo de aprovação

Todo pedido desce dos canais até o agente, e o agente só alcança modelos e sistemas pelos dois gateways; trocar o Bedrock pelo Azure OpenAI, ou o ECC pelo S/4HANA, muda uma caixa da última linha e nada acima dela.

### Camadas

| Camada | O que faz | Exemplos na Agro Vale |
| --- | --- | --- |
| Canais | Onde o usuário conversa com o agente | Microsoft Teams, portal interno, app de campo, Copilot Studio |
| Borda e identidade | Autentica o usuário, aplica limites de taxa, encaminha a requisição | Amazon API Gateway com autorizador JWT do Entra ID |
| Agentes e orquestração | Ciclo de raciocínio, memória de curto prazo, fluxos de várias etapas, aprovação humana | Agente em Python (LangGraph ou Strands Agents) em ECS Fargate ou Bedrock AgentCore Runtime |
| Gateway de modelos (LLM gateway) | API única para todos os modelos, roteamento, fallback, cotas, cache, registro de custo | LiteLLM Proxy próprio, ou camada interna sobre Bedrock e Azure OpenAI |
| Gateway de ferramentas | Expõe APIs internas como ferramentas (MCP), com autorização por usuário | Bedrock AgentCore Gateway ou servidores MCP próprios atrás do API Gateway |
| Conhecimento (RAG) | Ingestão, divisão em trechos, embeddings, busca híbrida, filtro por permissão | OpenSearch Serverless ou PostgreSQL com pgvector; manuais em S3 |
| Dados e sistemas | Fontes autorizadas | SAP S/4HANA via OData, data lake, SharePoint |
| Plataforma transversal | Segredos, logs, rastreamento, avaliação, guardrails, catálogo | Secrets Manager, OpenTelemetry, Langfuse, Bedrock Guardrails |

### Gateway de modelos e troca de fornecedor

O gateway é a peça central da independência. As aplicações chamam um endpoint interno com um nome lógico de modelo (por exemplo `chat-padrao`, `chat-raciocinio`, `embeddings-pt`), e o gateway traduz para o modelo e o provedor configurados naquele ambiente.

- **Interface estável:** adote um formato de requisição comum (o formato de Chat Completions compatível com OpenAI é o mais aceito por bibliotecas) e encapsule diferenças de tool calling e de streaming no gateway.
- **Roteamento e fallback:** se o provedor principal falhar ou estourar cota, o gateway tenta o secundário, registrando a troca.
- **Política por nome lógico:** a lista de modelos permitidos para dados confidenciais é diferente da lista para dados públicos; o gateway recusa a combinação errada.
- **Contabilidade:** cada chamada recebe cabeçalhos ou metadados com time, solução, ambiente e usuário, e o gateway grava tokens e custo estimado.
- **Opções:** LiteLLM Proxy (código aberto, hospedado na conta da empresa) cobre a maior parte disso; serviços gerenciados como o Bedrock reduzem operação, mas prendem o gateway a uma nuvem. Uma decisão comum é gateway próprio e leve na frente de Bedrock e Azure OpenAI. Como o gateway guarda chaves de todos os provedores, trate-o como sistema crítico: em março de 2026 uma versão publicada do pacote LiteLLM no PyPI (1.82.8) trazia código que roubava credenciais. Fixe versões e hashes, use um espelho interno de pacotes e imagens assinadas.

### Modelos

Mantenha um **catálogo de modelos aprovados** com finalidade, região de processamento, classificação de dados permitida, custo por milhão de tokens e resultado nas avaliações internas. Na AWS, o Amazon Bedrock dá acesso a modelos de vários fornecedores com IAM e VPC endpoints; na Microsoft, o Azure OpenAI hoje faz parte do Microsoft Foundry. Modelos abertos podem rodar em EKS com GPU quando o volume ou a sensibilidade justificar. A região de processamento importa para a LGPD, porque uso fora do Brasil é transferência internacional de dados.

### RAG (geração aumentada por recuperação)

1. **Ingestão:** um pipeline por fonte lê documentos (manuais em PDF, procedimentos no SharePoint), extrai texto, divide em trechos de 300 a 800 tokens e guarda metadados: unidade, equipamento, classificação e grupos com acesso.
2. **Indexação:** gera embeddings pelo gateway (nome lógico `embeddings-pt`) e grava no vector store junto com o texto para busca híbrida (vetorial mais palavra-chave).
3. **Recuperação:** a consulta filtra pelos grupos do usuário antes da busca, nunca depois; o filtro vem do token do Entra ID, não do que o modelo pede.
4. **Resposta:** o agente cita a fonte de cada trecho usado, e a avaliação mede se a resposta se apoia nos trechos.

Para trocar o vector store sem reescrever agentes, exponha a busca como uma ferramenta interna (`buscar_documentos`) e não como chamada direta ao banco.

### Tool calling e MCP

O modelo não executa nada: ele propõe uma chamada de ferramenta com argumentos estruturados, e o código do agente valida e executa. O **Model Context Protocol (MCP)** padroniza como as ferramentas são descritas e chamadas, de modo que a mesma ferramenta serve a um agente em Python, ao Copilot Studio ou a outro cliente compatível. A versão da especificação de 28/07/2026 tornou o protocolo sem estado, acrescentou cabeçalhos que deixam gateways rotearem sem ler o corpo da mensagem e endureceu a autorização OAuth.

Regras práticas para a plataforma:

- Cada sistema de negócio ganha um servidor MCP próprio, mantido pelo time dono do sistema (ex.: `mcp-manutencao-sap`).
- Ferramentas de leitura e de escrita ficam separadas; escrita exige confirmação humana ou um fluxo aprovado.
- O servidor MCP age com o token do usuário (delegação), nunca com uma credencial de serviço com acesso amplo.
- Todo servidor MCP é registrado no catálogo e só é alcançável pelo gateway de ferramentas.

### Orquestração

Use o padrão mais simples que resolve. Um agente único com 5 a 10 ferramentas atende a maioria dos casos. Um **fluxo determinístico** (passos fixos com o modelo em pontos específicos) é melhor quando o processo é conhecido, como triagem de chamados. **Vários agentes** com um coordenador só se justificam quando as tarefas têm ferramentas, permissões ou modelos diferentes. Em todos os casos, o estado do fluxo fica persistido (DynamoDB ou PostgreSQL) para permitir retomada e auditoria, e passos de risco param para aprovação humana.

### Registros de decisão

Cada escolha relevante vira um ADR curto: contexto, opções, decisão, consequências e como reverter. Exemplos de ADRs iniciais: gateway de modelos próprio ou gerenciado; vector store; framework de agentes; servidor MCP por sistema; região de processamento por classe de dado.

## Ambientes, infraestrutura como código e CI/CD

Cada ambiente fica em uma conta AWS separada, criada e configurada só por código, e só o pipeline publica em homologação e produção. Essa separação impede que um teste em desenvolvimento leia dados reais ou gaste a cota de produção.

### Organização das contas

| Conta (AWS Organizations) | Para que serve | Dados | Quem acessa |
| --- | --- | --- | --- |
| `plataforma-compartilhada` | Pipelines, registro de imagens (ECR), módulos Terraform, catálogo | Nenhum dado de negócio | Time da plataforma |
| `ia-dev` | Experimentos e desenvolvimento de agentes | Sintéticos ou anonimizados | Desenvolvedores, via SSO |
| `ia-hml` | Testes integrados e avaliação antes da publicação | Cópia mascarada ou amostra autorizada; SAP de qualidade | Pipeline; pessoas só com leitura |
| `ia-prd` | Agentes publicados | Reais, conforme a classificação aprovada | Pipeline; acesso humano por quebra-vidro registrado |
| `seguranca-logs` | Logs centralizados, CloudTrail, trilhas de auditoria | Logs | Segurança da informação |

Use IAM Identity Center ligado ao Entra ID para acesso humano, Service Control Policies para proibir ações fora das regiões aprovadas e um VPC por ambiente, com acesso ao Bedrock e aos demais serviços por VPC endpoints.

### Infraestrutura como código

- **Ferramenta:** Terraform (ou OpenTofu) é a escolha mais neutra quando há AWS e Azure ao mesmo tempo; o AWS CDK em Python é produtivo se a empresa ficar só na AWS. Escolha uma e registre em ADR.
- **Módulos:** `rede-base`, `gateway-modelos`, `vector-store`, `agente-servico` (ECS ou AgentCore), `servidor-mcp`, `observabilidade`. Cada módulo tem versão semântica e exemplos.
- **Estado:** estado remoto por conta (S3 com bloqueio), nunca compartilhado entre ambientes.
- **Variáveis por ambiente:** só o que muda entre ambientes (tamanho, modelos permitidos, limites) vai para arquivos `dev.tfvars`, `hml.tfvars`, `prd.tfvars`.
- **Política como código:** Checkov ou OPA verificam no pipeline regras como “nenhum bucket público” e “todo recurso com as tags `time`, `solucao` e `ambiente`”.

### Pipeline de CI/CD

1. **A cada pull request:** testes unitários, análise estática, varredura de dependências e de segredos, `terraform plan` comentado no PR e uma avaliação rápida do agente com 20 a 50 casos.
2. **Na mesclagem para a branch principal:** imagem construída e assinada, implantação automática em dev.
3. **Promoção para homologação:** implantação da mesma imagem, avaliação completa e testes de integração com SAP de qualidade.
4. **Promoção para produção:** só com o pedido de publicação aprovado (seção de aprovação), implantação gradual (canário de 10%) e reversão automática se erros ou custo por requisição saírem do limite.

Use GitHub Actions ou GitLab CI com federação OIDC para a AWS: o pipeline assume um papel IAM por ambiente e não guarda chaves de acesso.

### Separação de dados e credenciais

- Segredos (chaves de provedores, credenciais técnicas do SAP) ficam no AWS Secrets Manager de cada conta, com rotação, e são lidos em tempo de execução pelo papel IAM do serviço.
- Nenhuma credencial de produção existe em dev ou homologação, e nenhum agente de dev alcança a rede de produção.
- Chaves de criptografia (KMS) separadas por ambiente e por classe de dado.
- Os índices de RAG são reconstruídos em cada ambiente a partir das fontes daquele ambiente, nunca copiados de produção.
- Prompts e configurações de agentes são versionados no repositório, mas valores sensíveis entram só por referência ao cofre.

## Templates e aceleradores reutilizáveis

O template é o produto da plataforma: um time cria um agente novo com um comando e recebe, prontos, o esqueleto do código, a infraestrutura, o pipeline, a observabilidade e o conjunto inicial de avaliações. Se o caminho padrão for mais fácil que o caminho por fora, os times seguem o padrão sem precisar de fiscalização.

### Catálogo inicial de templates

| Template | Quando usar | O que já vem pronto |
| --- | --- | --- |
| Agente conversacional com RAG | Perguntas sobre documentos internos | Ingestão, índice, ferramenta `buscar_documentos`, citação de fontes, avaliação de fidelidade |
| Agente com ferramentas de negócio | Consultar ou agir em sistemas (SAP, CRM) | Cliente MCP, delegação do token do usuário, confirmação antes de escrita |
| Fluxo de documentos | Extrair dados de notas fiscais, laudos, contratos | Fila (SQS), processamento em lote, validação por esquema, revisão humana por amostragem |
| Servidor MCP | Expor uma API interna como ferramenta | Esqueleto em Python (SDK oficial do MCP), autorização OAuth, testes de contrato, registro no catálogo |
| Avaliação | Medir qualidade de qualquer agente | Conjunto de casos, métricas, execução no CI, relatório para o pedido de publicação |

### Estrutura de um repositório gerado

```text
assistente-manutencao/
  agente/            # código Python: ferramentas, prompts, fluxo
  prompts/           # prompts versionados, um arquivo por função
  avaliacoes/        # casos de teste (JSONL) e limiares de aprovação
  infra/             # chamada aos módulos Terraform da plataforma
  .github/workflows/ # pipeline padrão (não editar; atualizado pela plataforma)
  agente.yaml        # ficha do agente: dono, dados, modelos, ferramentas, riscos
  README.md
```

A ficha `agente.yaml` é a mesma informação que o fluxo de aprovação pede, o catálogo exibe e o gateway usa para aplicar cotas. Um exemplo resumido:

```yaml
nome: assistente-manutencao
dono: gerencia-manutencao-industrial
time_tecnico: squad-operacoes
classificacao_dados: interno-confidencial
dados_pessoais: sim   # nome e matrícula de técnicos
modelos: [chat-padrao, embeddings-pt]
ferramentas: [buscar_documentos, consultar_ordem_manutencao]
escrita_em_sistemas: nao
cota_mensal_usd: 400
unidades_piloto: [unidade-rio-verde]
```

### Aceleradores além dos templates

- **Biblioteca Python interna** (`plataforma-ia`): cliente do gateway, registro de telemetria, leitura de segredos, utilitários de mascaramento de dados pessoais. Os templates dependem dela, e a versão é atualizada por pull requests automáticos.
- **Portal do desenvolvedor:** Backstage ou equivalente, com o comando “criar agente”, o catálogo de agentes e servidores MCP e a documentação.
- **Biblioteca de prompts e ferramentas:** prompts de sistema revisados (tom, recusa, citação) e ferramentas comuns (consultar cadastro de colaborador, abrir chamado).
- **Ambiente de experimentação:** notebooks em dev com acesso ao gateway e a dados sintéticos, para provas de conceito sem atalhos de segurança.

### Como manter os templates vivos

Trate cada template como produto: tem dono, versão, notas de mudança e métricas (quantos agentes usam, quanto tempo leva do zero ao primeiro deploy). A meta da fase 2 é um time sair do zero para um agente rodando em dev no mesmo dia.

## Integrações: identidade, dados, APIs e SAP

O agente sempre age em nome de uma pessoa identificada, com as permissões dela, e só alcança dados e APIs registrados no catálogo. Isso vale para documentos, para o data lake e para o SAP, antes e depois da migração para o S/4HANA.

### Identidade corporativa com Microsoft Entra ID

| Protocolo | Para que serve na plataforma |
| --- | --- |
| OIDC | Login do usuário no portal e nos canais; o ID token diz quem é a pessoa |
| OAuth 2.0 (código de autorização com PKCE) | Obter o access token que o canal envia ao API Gateway |
| OAuth 2.0 on-behalf-of | O agente troca o token do usuário por outro token, com escopo menor, para chamar um servidor MCP ou uma API em nome da pessoa |
| OAuth 2.0 client credentials | Processos sem usuário (ingestão noturna), com permissões mínimas e revisão periódica |
| SAML 2.0 | Federação com sistemas mais antigos e com o IAM Identity Center da AWS para acesso humano aos consoles |

Pontos de desenho:

- **Registro de aplicações:** um registro no Entra ID por agente, com *app roles* (ex.: `Manutencao.Leitor`) atribuídas a grupos. O gateway e os servidores MCP checam a role no token.
- **Grupos para RAG:** os grupos do usuário (ou um identificador que permita consultá-los) filtram os documentos que o agente pode recuperar.
- **Sem segredo de cliente quando possível:** use credenciais federadas e identidades gerenciadas; para a AWS, o pipeline e os serviços usam papéis IAM, não chaves.
- **AWS:** o Bedrock AgentCore Identity gerencia identidades de agentes e a troca de tokens de entrada e saída, o que evita escrever essa lógica do zero; o API Gateway valida o JWT do Entra ID com um autorizador.
- **Copilot Studio:** consegue chamar um servidor MCP próprio como ferramenta, autenticando com OAuth 2.0 e Entra ID. Assim o mesmo servidor MCP atende os agentes em Python e os agentes de baixo código.

### Fontes de dados e APIs autorizadas

Crie um **catálogo de fontes** com dono, classificação, base legal na LGPD, frequência de atualização e forma de acesso. Na Agro Vale, as primeiras fontes são:

| Fonte | Classificação | Acesso pelo agente |
| --- | --- | --- |
| Manuais de equipamentos (PDF em S3) | Interno | RAG, sem dados pessoais |
| Procedimentos operacionais (SharePoint) | Interno | RAG, filtro por grupo do Entra ID |
| Ordens de manutenção (SAP PM) | Confidencial | Servidor MCP `mcp-manutencao-sap`, só leitura |
| Indicadores de produção (data lake) | Confidencial | Ferramenta SQL com consultas pré-aprovadas, nunca SQL livre |
| Cadastro de colaboradores | Pessoal | Fora do escopo inicial |

Toda API nova passa pelo API Gateway (ou por um gateway de ferramentas), com autenticação, limite de taxa e log, e ganha uma ferramenta descrita com esquema JSON de entrada e saída.

### SAP: do ECC ao S/4HANA

A migração é o motivo mais forte para não ligar agentes direto ao ERP. Os agentes chamam ferramentas de negócio estáveis (`consultar_ordem_manutencao`), e só a implementação do servidor MCP muda quando a unidade migra.

- **Use APIs publicadas.** A política de APIs da SAP, publicada em 27/04/2026, aceita APIs listadas no SAP Business Accelerator Hub e na documentação oficial, dentro dos limites declarados. Extração em larga escala e integração com agentes autônomos só por arquiteturas endossadas pela SAP, que incluem MCP e A2A; plataformas de IA de terceiros são permitidas por esses protocolos.
- **No S/4HANA:** prefira as APIs OData e de eventos do Business Accelerator Hub (por exemplo, as de ordens de manutenção) e mantenha o núcleo limpo (*clean core*), sem código customizado para servir o agente.
- **No ECC, durante a transição:** exponha só o necessário por serviços OData do Gateway da SAP ou pela SAP Integration Suite, e marque essas ferramentas no catálogo como temporárias.
- **Rede e identidade:** o SAP Cloud Connector ou conectividade privada liga a nuvem ao ERP; use propagação de identidade (*principal propagation*) para que o SAP veja o usuário real e aplique as autorizações dele.
- **Ofertas SAP:** a SAP BTP traz Joule Studio, o generative AI hub e suporte a MCP e A2A. Vale avaliar se parte dos agentes de ERP deve nascer lá, desde que publicada no mesmo catálogo e sob o mesmo fluxo de aprovação.
- **RISE with SAP:** se a migração for por RISE, confirme com a SAP e o parceiro quais APIs, conectividade e limites o contrato inclui antes de desenhar as integrações.

## Custos, limites, auditoria, acesso e observabilidade

Toda chamada de modelo ou de ferramenta gera um registro que responde a quatro perguntas: quem pediu, para qual solução, quanto custou e o que aconteceu. Com isso a plataforma cobra cada time pelo que usa, corta excessos antes da fatura e reconstrói qualquer resposta em uma auditoria.

### Gestão de custos por time e solução

- **Etiquetas obrigatórias:** `time`, `solucao`, `ambiente` e `centro_de_custo` em todo recurso de nuvem (verificado no pipeline) e em toda chamada ao gateway.
- **Atribuição na AWS:** o Bedrock permite atribuir custo por perfis de inferência de aplicação com etiquetas, por *projects* (lançados em abril de 2026, com suporte às APIs compatíveis com OpenAI) e por papel IAM de quem chamou. Combine com o Cost Explorer e o relatório CUR 2.0.
- **Atribuição no gateway:** como nem todo custo passa pela fatura da AWS (Azure OpenAI, outros provedores), o gateway grava tokens de entrada, de saída e de cache por chamada, multiplica pela tabela de preços vigente e publica no painel interno.
- **Showback antes de chargeback:** nos primeiros meses, mostre o custo a cada time sem cobrar; cobre quando os números estiverem estáveis e aceitos pela controladoria.

### Limites de consumo

| Nível | Limite | O que acontece ao atingir |
| --- | --- | --- |
| Usuário | Requisições por minuto e tokens por dia | Mensagem amigável e espera |
| Solução | Orçamento mensal da ficha `agente.yaml` | Alerta em 80%; em 100%, troca para modelo mais barato ou bloqueio, conforme a ficha |
| Time | Soma das soluções | Alerta ao gestor e à plataforma |
| Ambiente dev | Teto baixo por desenvolvedor | Bloqueio até o dia seguinte |

Os limites ficam no gateway, porque é o único ponto que vê todas as chamadas a tempo de agir. Gateways como o LiteLLM Proxy já trazem orçamento por time, com renovação periódica, e chaves associadas a cada time; os AWS Budgets servem como segunda linha de alerta. Reduza custo também na origem: cache de prompt, modelo menor para tarefas simples, resumo do histórico e limite de passos por execução do agente.

### Logs e trilhas de auditoria

- **Logs de aplicação:** estruturados em JSON, com o identificador do rastreamento, sem dados pessoais em texto aberto.
- **Trilha de auditoria:** registro imutável (S3 com Object Lock na conta `seguranca-logs`) de cada execução: usuário, agente e versão, prompt de sistema usado, ferramentas chamadas com argumentos, documentos recuperados, resposta, guardrails acionados.
- **Infraestrutura:** CloudTrail em todas as contas e invocações do Bedrock registradas.
- **Retenção:** defina com o jurídico e o encarregado de dados (DPO); conteúdo de conversas com dados pessoais deve ter prazo curto e mascaramento, enquanto metadados de auditoria podem durar mais.

### Controle de acesso

- Quem usa o agente: app roles e grupos do Entra ID.
- O que o agente pode fazer: lista fechada de ferramentas na ficha, aplicada pelo gateway de ferramentas.
- O que cada ferramenta pode ler: permissão do próprio usuário (delegação), nunca a soma de permissões de uma conta técnica.
- Quem administra: papéis separados para quem desenvolve, quem aprova e quem opera, revisados a cada trimestre.

### Observabilidade

Instrumente com **OpenTelemetry**, que tem convenções semânticas para IA generativa (atributos `gen_ai.*` para modelo, tokens e operação, e spans para agentes e ferramentas). O rastreamento é neutro: os mesmos dados podem ir para mais de um destino.

| Ferramenta | Melhor uso |
| --- | --- |
| Langfuse | Rastreio de cada conversa, custo por chamada, gestão de prompts e avaliações; código aberto, pode ser hospedado na conta da empresa |
| Datadog | Visão única de aplicação, infraestrutura e LLM quando a empresa já usa Datadog |
| Grafana (com Prometheus, Loki, Tempo) | Painéis e alertas de baixo custo, sob controle do time |
| CloudWatch e AgentCore Observability | Alternativa gerenciada dentro da AWS |

Painéis mínimos por agente: requisições, latência p50 e p95, taxa de erro, custo por dia e por requisição, passos por execução, guardrails acionados e nota das avaliações online. Alertas: erro acima de 2%, custo diário acima de 150% da média e queda da nota de fidelidade.

## Aprovação, publicação, LGPD, guardrails e avaliação

Um agente só chega à produção por um único caminho: pedido de publicação com a ficha preenchida, avaliação automatizada aprovada, revisão das áreas de risco e implantação pelo pipeline. O mesmo caminho vale para mudanças relevantes depois da publicação, como trocar o modelo, acrescentar uma ferramenta de escrita ou incluir uma nova fonte de dados.

### Classificação de risco

A intensidade da revisão depende do risco, para não travar agentes simples.

| Nível | Exemplo | Revisões exigidas |
| --- | --- | --- |
| Baixo | Busca em manuais sem dados pessoais | Dono do negócio e plataforma |
| Médio | Consulta ao SAP com dados pessoais de colaboradores | + Segurança da informação e encarregado de dados (DPO) |
| Alto | Agente que grava no SAP, decide sobre pessoas ou atende público externo | + Jurídico e comitê de IA; piloto limitado e revisão humana das ações |

A classificação parte da política de uso de IA da empresa. Se ela ainda não existir, a plataforma ajuda a escrevê-la na fase 0, com usos permitidos, proibidos e que exigem aprovação.

### Fluxo de aprovação

*Diagram: Só chega à produção o agente aprovado em todas as revisões (fluxo de aprovação e publicação · 5 etapas, 1 decisão)*

Pedido · PR com a ficha · agente.yaml\
Checagens · avaliação, segurança, · modelos e orçamento\
Revisões · por nível de risco: · negócio, SI, DPO\
Aprovado?\
Publicação · canário de 10% · pelo pipeline\
Catálogo · versão e dono · revisão semestral\
não: o time corrige e reenvia\
sim

Qualquer reprovação, automática ou humana, devolve o pedido ao time; só o pipeline publica, e todo agente publicado entra no catálogo com data de revisão.

1. **Pedido:** o time abre um pull request que muda a ficha `agente.yaml` para `status: publicar`. O pipeline gera o relatório de avaliação e o anexa ao pedido.
2. **Checagens automáticas:** avaliação acima dos limiares, varredura de segurança sem achados críticos, guardrails configurados, modelos e ferramentas dentro do catálogo, orçamento definido.
3. **Revisões humanas:** conforme o nível de risco, cada área aprova no próprio pull request (regras de revisores obrigatórios) ou numa ferramenta de chamados ligada a ele.
4. **Publicação:** com as aprovações, o pipeline implanta em produção (canário primeiro) e registra o agente no catálogo com versão, dono e data.
5. **Revisão periódica:** a cada 6 meses, ou quando o modelo mudar, o dono confirma que o agente ainda é necessário e reexecuta a avaliação.

### LGPD na prática

- **Base legal e finalidade** de cada fonte com dados pessoais registradas na ficha e no catálogo.
- **Minimização:** a ferramenta devolve só os campos que o agente precisa; nome e matrícula, não CPF.
- **Relatório de impacto (RIPD)** para agentes de risco médio e alto que tratam dados pessoais.
- **Transferência internacional:** processar dados pessoais em modelo hospedado fora do Brasil é transferência internacional. Desde 23/08/2025 vale o prazo de adequação da Resolução CD/ANPD nº 19/2024, que exige cláusulas-padrão contratuais ou outro mecanismo aceito. Prefira regiões no Brasil quando disponíveis e confira os contratos com cada provedor.
- **Direitos dos titulares e incidentes:** saiba localizar e apagar dados de uma pessoa nos logs e índices, e inclua agentes no plano de resposta a incidentes.
- **Regulação de IA:** o PL 2338/2023 (marco legal da IA) foi aprovado no Senado, e a Câmara adiou a votação para fevereiro de 2027, segundo notícias de 21/12/2026. Acompanhe, porque ele pode criar obrigações por nível de risco.

### Guardrails

Guardrails são controles fora do modelo que barram entradas e saídas indevidas.

- **Na entrada:** detecção de injeção de prompt (inclusive em documentos recuperados e respostas de ferramentas), tópicos proibidos, mascaramento de dados pessoais.
- **Na saída:** filtro de conteúdo, checagem de fundamentação nas fontes (para RAG), bloqueio de dados sensíveis.
- **Nas ações:** lista fechada de ferramentas, validação de argumentos por esquema, confirmação humana antes de escrita e limite de passos.

O Amazon Bedrock Guardrails oferece filtros de conteúdo, ataques de prompt, tópicos negados, filtros de dados sensíveis, checagem de fundamentação e checagens por raciocínio automatizado. Para manter a independência, chame os guardrails pelo gateway, como uma etapa que pode ser trocada por outra solução.

### Avaliação de modelos e agentes

| Tipo | O que mede | Como |
| --- | --- | --- |
| Conjunto de referência | Acerto nas perguntas reais do negócio | 100 a 300 casos escritos com os usuários, com resposta esperada e fontes |
| Fidelidade (RAG) | Se a resposta se apoia nos trechos recuperados | Modelo avaliador com rubrica, calibrado contra notas humanas |
| Uso de ferramentas | Ferramenta certa, argumentos certos, sem chamadas desnecessárias | Casos com trajetória esperada |
| Segurança | Resistência a injeção de prompt, vazamento e pedidos proibidos | Conjunto adversarial mantido pela segurança |
| Regressão | Se a nova versão piorou algo | Mesmo conjunto rodado a cada PR e a cada troca de modelo |
| Online | Qualidade em produção | Amostra de conversas avaliada por modelo e por pessoas, mais o retorno dos usuários |

A troca de fornecedor só é segura porque existe esse conjunto: antes de mudar `chat-padrao` de um modelo para outro, rode a avaliação completa nos dois e compare qualidade, latência e custo. Ferramentas úteis: Langfuse (datasets e avaliações), Ragas e DeepEval (métricas de RAG e agentes), Promptfoo (testes adversariais e regressão), AgentCore Evaluations e as avaliações do Microsoft Foundry.

## Documentação, capacitação e comunicação com gestores

O trabalho termina quando o time interno publica e opera agentes sozinho. Por isso a documentação, o treinamento e a passagem de responsabilidades começam na fase 1, e não no fim do projeto.

### O que documentar

| Documento | Público | Conteúdo |
| --- | --- | --- |
| Visão da plataforma | Gestores e áreas de negócio | O que a plataforma oferece, como pedir um agente, custos e prazos |
| Arquitetura e ADRs | Arquitetos e segurança | Desenho atual e por que cada escolha foi feita |
| Guia do desenvolvedor | Times que criam agentes | Do template ao primeiro deploy, passo a passo |
| Manual de operação | Time da plataforma | Painéis, alertas, procedimentos para incidentes e para troca de modelo |
| Política e fluxo de aprovação | Todos | Níveis de risco, quem aprova e o que levar |

Mantenha tudo junto do código (Markdown no repositório, publicado no portal do desenvolvedor) para que a documentação mude no mesmo pull request que a plataforma.

### Plano de capacitação

1. **Trilha de fundamentos (todos os desenvolvedores, 8 horas):** como funcionam LLMs, prompts, RAG e tool calling; limites e riscos; política de uso de IA.
2. **Trilha da plataforma (times que criam agentes, 16 horas):** criar um agente pelo template, escrever avaliações, ler rastros no Langfuse, pedir publicação.
3. **Trilha de operação (time da plataforma):** Terraform dos módulos, gateway, resposta a incidentes, troca de fornecedor em homologação.
4. **Pareamento:** cada agente das fases 3 e 4 é construído por uma pessoa da consultoria e uma do time interno; no segundo agente os papéis se invertem.
5. **Comunidade de prática:** encontro quinzenal para mostrar agentes, problemas e novidades de modelos.

### Explicar decisões a gestores

Gestores decidem com três informações: o que muda para o negócio, quanto custa e qual o risco. Um formato que funciona para cada decisão:

- **Decisão em uma frase:** “Vamos usar um gateway de modelos próprio.”
- **Por que importa:** “Permite trocar de fornecedor em dias e controlar o gasto por área.”
- **Opções consideradas e custo de cada uma**, em reais por mês e em horas do time.
- **Risco e como é tratado:** “Se o fornecedor principal subir preços, migramos o agente sem reescrevê-lo.”
- **O que precisamos do gestor:** aprovação, orçamento ou uma pessoa da área para testar.

Use analogias do próprio negócio: o gateway é como a central de compras, que negocia com vários fornecedores e controla quanto cada unidade gasta. Mostre um painel com custo por área e uso real dos agentes em vez de slides com promessas, e leve sempre a avaliação com exemplos de respostas certas e erradas.

## Mapa de requisitos, exercícios e plano de estudo

Cada requisito e diferencial abaixo tem o que estudar e um exercício que vira evidência num portfólio. Juntos, os exercícios montam uma versão pequena da plataforma da Agro Vale num repositório público, sem dados reais.

### Requisitos

| Requisito | O que estudar | Exercício prático |
| --- | --- | --- |
| Engenharia de software ou plataforma, com 2 anos de LLMs em produção | Platform engineering, SLOs, versionamento de prompts, incidentes com LLM | Escrever um relato de um sistema com LLM que você operou: métricas, falhas e correções |
| Arquitetura de agentes: tool calling, RAG, MCP, orquestração | Especificação MCP (versão 2026-07-28), padrões de agentes, LangGraph ou Strands | Servidor MCP `consultar_ordem_manutencao` com dados falsos e um agente que o usa junto com RAG |
| Domínio de Python | Tipagem, asyncio, Pydantic, FastAPI, testes com pytest | Biblioteca `plataforma-ia` com cliente do gateway, testes e publicação interna |
| Cloud, preferencialmente AWS | Bedrock, Lambda, ECS ou EKS, IAM, API Gateway, AgentCore | Implantar o agente em ECS Fargate atrás do API Gateway, chamando o Bedrock por VPC endpoint |
| Infraestrutura como código e CI/CD | Terraform (módulos, estado remoto), CDK, GitHub Actions com OIDC | Módulos Terraform para dev e hml e pipeline com plan no PR e avaliação automática |
| Identidade: Entra ID, OAuth 2.0, OIDC, SAML | Fluxos de código com PKCE, on-behalf-of, client credentials, app roles, federação SAML | Login com Entra ID num tenant de desenvolvedor e repasse do token do usuário até o servidor MCP |
| Observabilidade e custo de modelos | OpenTelemetry e convenções `gen_ai`, Langfuse, Grafana, atribuição de custos no Bedrock | Painel com custo por time e alerta de orçamento acionado por um teste de carga |
| Segurança e governança: segredos, dados sensíveis, LGPD, controles de IA | Secrets Manager, KMS, OWASP Top 10 para aplicações com LLM (edição 2026, com injeção de prompt, agência excessiva e consumo sem limite), LGPD, Resolução CD/ANPD nº 19/2024 | Modelo de ameaças do Assistente de Manutenção e um RIPD simplificado |
| Explicar decisões a gestores | Registros de decisão (ADR), comunicação de custo e risco | Uma página e 5 slides defendendo o gateway próprio para um diretor industrial |

### Diferenciais

| Diferencial | O que estudar | Exercício prático |
| --- | --- | --- |
| Plataforma interna de IA, LLM gateway ou catálogo de agentes | LiteLLM Proxy, Backstage, padrões de plataforma interna | Gateway com dois provedores, fallback e cota por time; catálogo lendo as fichas `agente.yaml` |
| Microsoft 365, Copilot Studio ou Azure OpenAI | Copilot Studio com ferramentas MCP, Azure OpenAI no Microsoft Foundry | Ligar o mesmo servidor MCP a um agente do Copilot Studio |
| Dados SAP, S/4HANA, RISE ou integração de ERP | Business Accelerator Hub, OData, política de APIs da SAP, BTP, Cloud Connector | Ferramenta MCP contra a API sandbox de ordens de manutenção do Business Accelerator Hub |
| Avaliação, guardrails e qualidade de resposta | Ragas, DeepEval, Promptfoo, Bedrock Guardrails, modelos avaliadores | Conjunto de 100 casos, métricas no CI e teste adversarial de injeção via documento |
| RPA ou automação em Python | Automação de processos, filas, idempotência; quando um agente substitui um robô e quando não | Fluxo de leitura de notas fiscais com extração por LLM e revisão humana |
| Indústria, agronegócio ou várias unidades | Processos de manutenção, safra e logística; dados por unidade | Desenhar como o filtro por unidade entra no RAG e nas cotas |
| Certificações AWS ou Azure | Trilhas oficiais de IA e de arquitetura da AWS e da Microsoft | Escolher uma certificação de IA e uma de arquitetura e marcar datas |

Os nomes e o conteúdo das certificações mudam com frequência; confira as páginas oficiais da AWS e da Microsoft antes de se inscrever.

### Plano de estudo em 8 semanas

| Semana | Foco | Entrega |
| --- | --- | --- |
| 1 | Fundamentos de agentes, MCP e RAG | Agente local com uma ferramenta e RAG sobre 10 manuais públicos |
| 2 | Gateway de modelos | LiteLLM com dois provedores, nomes lógicos e fallback |
| 3 | AWS e infraestrutura como código | Terraform de dev: rede, ECS, API Gateway, Secrets Manager |
| 4 | Identidade | Entra ID com OIDC no canal e on-behalf-of até o servidor MCP |
| 5 | CI/CD e avaliação | Pipeline com testes, plan, avaliação de 100 casos e implantação em hml |
| 6 | Observabilidade e custos | OpenTelemetry, Langfuse, painel de custo por time e alertas |
| 7 | Governança | Guardrails, fluxo de aprovação no PR, modelo de ameaças, RIPD |
| 8 | SAP, Copilot Studio e comunicação | Ferramenta SAP de sandbox, agente no Copilot Studio, ADRs e apresentação para gestores |

Com 8 a 10 horas por semana, o plano produz um repositório demonstrável e um roteiro para conversar sobre cada item da vaga com exemplos próprios.

## Fontes

Páginas consultadas em 23/12/2026. Nomes de serviços e versões mudam com frequência; confira a página antes de decidir.

- [Especificação MCP 2026-07-28: o que mudou](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [Documentação do Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/)
- [Componentes do Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-components.html)
- [Atribuição de custo do Bedrock por usuário e papel IAM (abril de 2026)](https://aws.amazon.com/about-aws/whats-new/2026/04/bedrock-iam-cost-allocation)
- [Amazon Bedrock Projects para gestão de custos (abril de 2026)](https://aws.amazon.com/jp/blogs/machine-learning/manage-ai-costs-with-amazon-bedrock-projects/)
- [Azure OpenAI no Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/overview)
- [Copilot Studio com servidor MCP e Entra ID](https://learn.microsoft.com/graph/mcp-server/use-enterprise-mcp-server-copilot-studio)
- [Política de APIs da SAP, visão geral (abril de 2026)](https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260530_sap_api_policy_overview.pdf)
- [Novas capacidades agênticas na SAP BTP](https://news.sap.com/2025/11/new-agentic-capabilities-sap-btp-supercharge-developers/)
- [Convenções semânticas de IA generativa do OpenTelemetry](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-agent-spans/index.md)
- [Orçamentos por time no LiteLLM Proxy](https://docs.litellm.ai/docs/proxy/team_budgets)
- [Ataque à cadeia de suprimentos do LiteLLM (InfoQ, março de 2026)](https://infoq.com/news/2026/03/litellm-supply-chain-attack/)
- [OWASP Top 10 para aplicações com LLM 2026 (CSA)](https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters)
- [Fim do período de adequação às cláusulas-padrão da ANPD (Mayer Brown)](https://www.mayerbrown.com/pt/insights/publications/2025/08/end-of-grace-period-implementation-of-brazils-standard-contractual-clauses-in-international-transfers-of-personal-data)
- [Câmara adia para 2027 a votação do PL da IA (Olhar Digital, 21/12/2026)](https://olhardigital.com.br/2026/12/21/inteligencia-artificial/camara-adia-para-2027-votacao-do-pl-da-ia-apos-pressao-de-empresas/)
