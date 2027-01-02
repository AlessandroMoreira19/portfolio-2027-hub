# Roadmap de Portfólio de Engenharia de Software — 2027

> **Objetivo:** 365 dias consecutivos de contribuições reais de engenharia de software (`01/01/2027` a `31/12/2027`, execução diária às `09:00 America/Sao_Paulo`), construindo **12 sistemas completos de nível de produção** cobrindo Backend Distribuído, Banco de Dados, Front-End de Alta Performance, Observabilidade, Mobile Offline-First, Tempo Real, IA/RAG, Agentes com Guardrails, Segurança, Open Source, IaC/DevOps e Micro-SaaS.

## Governança e Estado Atual

- **Repositório Central:** `AlessandroMoreira19/portfolio-2027-hub`
- **Protocolo de Execução:** [`AGENTS.md`](./AGENTS.md)
- **Fuso Horário Oficial:** `America/Sao_Paulo` (`UTC-03:00`)
- **Fase Atual:** `Fase 2 — Entrega Diária (02/01/2027)`
- **Mês Ativo:** `01 — Janeiro (ledger-api-2027)`

---

## Matriz Anual dos 12 Projetos (2027)

| # | Mês | Projeto | Repositório | Stack & Foco Técnico | Status | Resumo / Entregas |
| :-: | :--- | :--- | :--- | :--- | :---: | :--- |
| 01 | Janeiro | API de Ledger Financeiro com Idempotência | [`ledger-api-2027`](https://github.com/AlessandroMoreira19/ledger-api-2027) | PostgreSQL, transações ACID, locks de concorrência, chaves de idempotência e webhooks | Em andamento | Kickoff em 01/01/2027 (estrutura, Docker, CI, 22 testes). Dia 02/01/2027: Issue #2 concluída (modelagem de contas, UUIDv4, ISO 4217, plano de contas, ciclo de vida e 30 testes). ADR-0001 indexado. |
| 02 | Fevereiro | Rate Limiter e Fila de Jobs Distribuída | - | Token Bucket / Sliding Window, processamento assíncrono, retentativas com backoff exponencial e cache em memória | Planejado | Kickoff em 01/02/2027 (`distributed-rate-limiter-queue-2027`) |
| 03 | Março | Dashboard Analítico de Alta Performance | - | Queries SQL otimizadas com índices, paginação por cursor, agregações rápidas e front-end em React/TypeScript | Planejado | Kickoff em 01/03/2027 (`high-perf-analytics-dashboard-2027`) |
| 04 | Abril | Monitor de Uptime e Latência | - | Workers agendados monitorando APIs, cálculo de latência P95/P99, taxa de erro, histórico e alertas automáticos | Planejado | Kickoff em 01/04/2027 (`uptime-latency-monitor-2027`) |
| 05 | Maio | App Mobile Offline-First com Sincronização | - | React Native/Expo, banco local offline e resolução de conflitos ao reconectar | Planejado | Kickoff em 01/05/2027 (`offline-first-mobile-sync-2027`) |
| 06 | Junho | Plataforma Colaborativa em Tempo Real | - | WebSockets e Pub/Sub com presença de usuários ao vivo | Planejado | Kickoff em 01/06/2027 (`realtime-collab-platform-2027`) |
| 07 | Julho | Sistema RAG com Busca Híbrida | - | Indexação de PDFs/docs, busca vetorial com pgvector no PostgreSQL + busca textual, citações de fonte e avaliação | Planejado | Kickoff em 01/07/2027 (`hybrid-rag-pgvector-2027`) |
| 08 | Agosto | Agente de Automação com Guardrails | - | Function calling estruturado, validação estrita de saída, controle de tokens/custos e trilha de auditoria | Planejado | Kickoff em 01/08/2027 (`guarded-automation-agent-2027`) |
| 09 | Setembro | Scanner de Segurança para APIs e Repositórios | - | CLI/Web que audita headers HTTP, detecta vazamento de segredos e checa falhas OWASP | Planejado | Kickoff em 01/09/2027 (`api-repo-security-scanner-2027`) |
| 10 | Outubro | Biblioteca Pública + Open Source | - | Pacote utilitário real com versionamento semântico, >90% de cobertura de testes e documentação completa | Planejado | Kickoff em 01/10/2027 (`oss-utility-library-2027`) |
| 11 | Novembro | Infraestrutura como Código (IaC) + CI/CD Completo | - | Terraform, Docker multi-stage, GitHub Actions, logs estruturados e painel de métricas para um dos projetos anteriores | Planejado | Kickoff em 01/11/2027 (`iac-cicd-observability-2027`) |
| 12 | Dezembro | Projeto Capstone | - | Micro-SaaS completo em produção unindo arquitetura limpa, autenticação, automação/IA, testes E2E e monitoramento | Planejado | Kickoff em 01/12/2027 (`capstone-micro-saas-2027`) |

---

## Ciclo Padrão de Execução Mensal (28 a 31 Issues)

Cada repositório mensal segue uma cadência estruturada de engenharia em 4 ondas semanais:

1. **Semana 1 — Fundação, Modelagem de Dados e Setup:** Inicialização arquitetural, containerização com Docker, pipeline de CI/CD, migrações/esquemas de dados, contratos de domínio e invariantes principais.
2. **Semana 2 — Core, Algoritmos e Regras de Negócio:** Implementação dos motores centrais do sistema, controle de concorrência, resiliência, algoritmos críticos e cobertura de testes unitários rigorosa.
3. **Semana 3 — Interface/CLI, Integrações e Casos de Borda:** Camadas de exposição (REST/WebSockets/CLI/UI), webhooks, tratamento determinístico de falhas, timeouts, retentativas e casos extremos.
4. **Semana 4 — Testes E2E, Observabilidade, Otimização e Fechamento:** Suítes de integração/E2E, benchmarks de performance, telemetria/logs estruturados, hardening de segurança, deploy reproduzível e consolidação da documentação final.

---

## Escopo Técnico Detalhado por Mês

### 01. Janeiro — API de Ledger Financeiro com Idempotência (`ledger-api-2027`)
- Partidas dobradas imutáveis (débito/crédito), saldo consistente sob alta concorrência (`SELECT ... FOR UPDATE` / locks otimistas) e isolamento transacional ACID em PostgreSQL.
- Camada de chaves de idempotência com expiração e hash de payload para evitar cobranças ou lançamentos duplicados.
- Disparo confiável de webhooks assinados (HMAC-SHA256) com padrão Outbox e retentativas.

### 02. Fevereiro — Rate Limiter e Fila de Jobs Distribuída (`distributed-rate-limiter-queue-2027`)
- Algoritmos Token Bucket e Sliding Window Log/Counter com operações atômicas e baixa latência em memória.
- Fila de processamento assíncrono com priorização, visibilidade de lease, Dead-Letter Queue (DLQ) e backoff exponencial com jitter.
- Métricas em tempo real de throughput, rejeições HTTP `429` e latência de processamento.

### 03. Março — Dashboard Analítico de Alta Performance (`high-perf-analytics-dashboard-2027`)
- Modelagem analítica com índices compostos/parciais, views materializadas, paginação por cursor (`keyset pagination`) e planos de execução validados (`EXPLAIN ANALYZE`).
- API de agregações rápidas para séries temporais e coortes sem degradação em grandes volumes.
- Front-end reativo em React + TypeScript com virtualização de tabelas, cache inteligente e filtros dinâmicos.

### 04. Abril — Monitor de Uptime e Latência (`uptime-latency-monitor-2027`)
- Agendador distribuído de health-checks HTTP/TCP com medição precisa de DNS, handshake TLS e TTFB.
- Cálculo incremental de percentis de latência (`P50`, `P95`, `P99`), disponibilidade (SLA/SLO) e janelas de taxa de erro.
- Detecção de incidentes com deduplicação (anti-flapping), linha do tempo histórica e disparo automático de alertas.

### 05. Maio — App Mobile Offline-First com Sincronização (`offline-first-mobile-sync-2027`)
- Aplicativo React Native / Expo operando 100% offline sobre banco relacional local com fila persistente de mutações (`outbox`).
- Protocolo de sincronização incremental bidirecional (`pull`/`push` baseado em cursores/timestamps lógicos) ao restaurar conectividade.
- Estratégias determinísticas de resolução de conflitos e auditoria de divergências.

### 06. Junho — Plataforma Colaborativa em Tempo Real (`realtime-collab-platform-2027`)
- Servidor WebSockets resiliente com reconexão automática, heartbeats e barramento Pub/Sub para múltiplos nós.
- Presença de usuários ao vivo (cursores, status ativo, salas/documentos compartilhados) e propagação de eventos de baixa latência.
- Sincronização concorrente consistente, controle de permissões por sessão e testes de múltiplos clientes simultâneos.

### 07. Julho — Sistema RAG com Busca Híbrida (`hybrid-rag-pgvector-2027`)
- Pipeline de ingestão, chunking semântico e indexação de PDFs e documentação técnica com metadados rastreáveis.
- Busca híbrida combinando similaridade vetorial (`pgvector` no PostgreSQL) + busca lexical full-text (`tsvector`/BM25) via Reciprocal Rank Fusion (RRF).
- Geração ancorada com citações verificáveis por trecho e suíte automatizada de avaliação de relevância/fidelidade.

### 08. Agosto — Agente de Automação com Guardrails (`guarded-automation-agent-2027`)
- Orquestração de agentes com `function calling` tipado, validação estrita de esquemas de entrada/saída e políticas de permissão por ferramenta.
- Orçamento rigoroso de tokens, custo máximo por execução, circuit breakers contra loops e sanitização contra prompt injection.
- Trilha completa de auditoria reproduzível registrando cada decisão, chamada de ferramenta e validação aplicada.

### 09. Setembro — Scanner de Segurança para APIs e Repositórios (`api-repo-security-scanner-2027`)
- Ferramenta CLI e interface Web para inspeção automatizada de headers de segurança HTTP (CSP, HSTS, CORS, cookies).
- Motor de detecção estática de segredos expostos (entropia + padrões de credenciais) em árvores Git e arquivos de configuração.
- Verificações baseadas no OWASP API Security Top 10 com relatórios exportáveis em JSON/SARIF/Markdown e severidade classificada.

### 10. Outubro — Biblioteca Pública + Open Source (`oss-utility-library-2027`)
- Pacote utilitário modular, zero ou mínimas dependências, API ergonômica tipada e compatibilidade multiplataforma.
- Versionamento Semântico estrito (`SemVer`), changelog automatizado, cobertura de testes superior a `90%` e testes baseados em propriedades.
- Documentação pública completa com exemplos executáveis, guia de contribuição (`CONTRIBUTING.md`) e pipeline de release automatizado.

### 11. Novembro — Infraestrutura como Código (IaC) + CI/CD Completo (`iac-cicd-observability-2027`)
- Provisionamento declarativo e modular com Terraform (ambientes isolados, validação estática, segurança de estado e menor privilégio).
- Builds Docker multi-stage enxutos, assinatura/scan de imagens e esteiras completas de CI/CD no GitHub Actions com gates de qualidade e rollback.
- Stack de observabilidade com logs estruturados (JSON/correlação) e painel de métricas operacionais aplicado a um dos sistemas anteriores do portfólio.

### 12. Dezembro — Projeto Capstone (`capstone-micro-saas-2027`)
- Micro-SaaS completo pronto para produção integrando Arquitetura Limpa, autenticação/autorização segura e multi-tenancy.
- Fluxos reais de negócio com automação/IA assistida por guardrails, billing/quotas simulados e persistência transacional.
- Suíte completa de testes unitários, integração e E2E, observabilidade ponta a ponta e documentação arquitetural consolidada.

---

## Histórico de Progresso e Fases

| Data (`America/Sao_Paulo`) | Fase | Mês / Escopo | Evento Registrado |
| :---: | :--- | :--- | :--- |
| `2026-12-16` | Fase 0 — Preparação | Hub Central (`portfolio-2027-hub`) | Estruturação inicial do `ROADMAP-2027.md`, protocolo `AGENTS.md`, validador automatizado com suíte de testes e pipeline de CI via Draft PR em 3 commits atômicos. Repositório de Janeiro preservado para início estrito em `01/01/2027`. |
| `2027-01-01` | Fase 1 — Kickoff Mensal | Mês 01 (`ledger-api-2027`) | Kickoff do Mês 01 concluído: repositório público criado no GitHub, arquitetura em Python/FastAPI/PostgreSQL, Docker multi-stage, suíte de 22 testes unitários/concorrência/idempotência/outbox 100% passando, pipeline de CI no GitHub Actions e 31 issues técnicas abertas para o ciclo de 4 semanas. |
| `2027-01-02` | Fase 2 — Entrega Diária | Mês 01 (`ledger-api-2027`) | Issue #2 implementada localmente com 30 testes unitários passando. Contingência de escopo de token em sessão headless formalizada no ADR-0001 com validação automatizada e submissão de Draft PR no hub central. |

---

## Registro de Contingências e ADRs

> Sempre que a **Regra de Contingência** da Fase 2 for acionada por bloqueio técnico externo ou de build no repositório mensal, o diagnóstico técnico e o respectivo Architecture Decision Record (ADR) devem ser indexados nesta seção.

| ADR | Data | Título | Status | Resumo Técnico |
| :---: | :---: | :--- | :---: | :--- |
| [`ADR-0001`](./docs/adr/ADR-0001-scheduled-token-scoping.md) | `2027-01-02` | Gestão de Escopo de Tokens de Integração GitHub em Sessões Agendadas Autônomas | Aceito | Protocolo de continuidade para contornar restrição de escopo de tokens de integração gerados pelo GitHub App em sessões headless de repositórios criados dinamicamente, mantendo a integridade da suíte de testes no repositório mensal e submetendo a governança/ADR no hub central. |

