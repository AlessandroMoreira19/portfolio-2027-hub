# AGENTS.md — Protocolo Oficial de Execução Diária (Portfólio 2027)

Este documento define as **regras inegociáveis de governança** e o **protocolo diário por data** para o agente autônomo responsável pela execução dos **365 dias consecutivos de engenharia de software em 2027** (`01/01/2027` até `31/12/2027`, todos os dias às `09:00` no fuso `America/Sao_Paulo`).

> **Importante:** Este arquivo é carregado automaticamente em todas as sessões remotas vinculadas ao projeto no Antigravity. Todas as instruções abaixo são obrigatórias.

---

## Passo 0 — Verificação de Data e Identidade Git (Antes de Qualquer Commit)

Antes de criar qualquer commit em `portfolio-2027-hub` ou em qualquer repositório mensal de 2027:

1. **Verifique a data oficial em `America/Sao_Paulo`:**
   ```bash
   TODAY=$(TZ=America/Sao_Paulo date +%Y-%m-%d)
   DAY=$(TZ=America/Sao_Paulo date +%d)
   TOMORROW_DAY=$(TZ=America/Sao_Paulo date -d "$TODAY + 1 day" +%d)
   ```
2. **Configure a identidade Git da conta principal `AlessandroMoreira19` (`--global` e `--local`):**
   ```bash
   git config --global user.name "Alessandro Di Pietro Moreira"
   git config --global user.email "157928524+AlessandroMoreira19@users.noreply.github.com"
   git config --local user.name "Alessandro Di Pietro Moreira"
   git config --local user.email "157928524+AlessandroMoreira19@users.noreply.github.com"
   git var GIT_AUTHOR_IDENT
   ```
   > Nunca mantenha `user.email=noreply@github.com` genérico do ambiente virtual; o e-mail vinculado à conta GitHub principal (`157928524+AlessandroMoreira19@users.noreply.github.com`) é obrigatório para contabilizar as contribuições no perfil `AlessandroMoreira19`.

---

## Regras Globais Inegociáveis

1. **Zero Commits Vazios ou Cosméticos:** NUNCA faça commits vazios (`--allow-empty`), alterações cosméticas inúteis ou código de produção sem testes automatizados correspondentes.
2. **Proteção Absoluta da `main`:** NUNCA dê push direto na branch `main`. Sempre crie uma branch semântica (`feat/issue-<numero>`, `test/...`, `docs/...`, `refactor/...`, `ci/...`, `chore/...`) e abra um **Draft Pull Request** (`gh pr create --draft`).
3. **Commits Atômicos Obrigatórios (>= 3 por entrega diária):** Nunca agrupe a entrega do dia em 1 único commit gigante. Divida cada Issue/entrega diária em **pelo menos 3 commits semânticos reais e coerentes** antes de abrir o PR:
   - **Commit 1 (`feat:`, `fix:` ou `refactor:` — ou `chore:` no Kickoff):** Implementação principal da funcionalidade, correção ou estrutura base.
   - **Commit 2 (`test:` — ou `ci:` no Kickoff):** Testes unitários e/ou de integração cobrindo a implementação e casos de borda (ou pipeline de linter/testes/CI no Kickoff).
   - **Commit 3 (`docs:`, `chore:` ou `ci:`):** Atualização de documentação técnica, `README.md`, comentários de API, variáveis de ambiente ou ajustes de CI relacionados à tarefa.
4. **Qualidade Verificada Antes do Push:** Antes de abrir qualquer PR, execute o linter e a suíte de testes completa do projeto. **Só faça push se 100% das verificações passarem.**
   - No `portfolio-2027-hub`, execute obrigatoriamente:
     ```bash
     ruff check scripts tests
     python3 -m unittest discover -s tests -v
     python3 scripts/validate_hub.py
     ```
5. **Resumo Técnico Padronizado em Todo Draft PR:** No corpo de cada Draft PR, escreva um resumo técnico curto contendo obrigatoriamente as três seções abaixo para revisão, estudo para entrevistas técnicas e merge:
   - `## O que foi feito`
   - `## Decisões técnicas`
   - `## Como testar`
6. **Autoria Git Verificada:** Garanta e audite (`git log -n 3 --format="%h %an <%ae> %s"`) que o e-mail do autor configurado nos commits é `157928524+AlessandroMoreira19@users.noreply.github.com` (`Alessandro Di Pietro Moreira`).
7. **Rastreabilidade Central no Hub:** Registre o progresso no [`ROADMAP-2027.md`](./ROADMAP-2027.md) do repositório `AlessandroMoreira19/portfolio-2027-hub` (sempre via branch + commits atômicos + validação + Draft PR) sempre que houver mudança de fase, contingência/ADR ou fechamento de mês.

---

## Protocolo de Execução por Data

### FASE 0 — Preparação (Antes de `01/01/2027`)
- Criar e organizar [`ROADMAP-2027.md`](./ROADMAP-2027.md) e `AGENTS.md` no repositório `AlessandroMoreira19/portfolio-2027-hub`, acompanhados de validação automatizada, testes e CI, via Draft PR com commits atômicos.
- **Restrição estrita:** NÃO iniciar nem criar o repositório de Janeiro antes de `01/01/2027`.

### FASE 1 — DIA 1 de Cada Mês de 2027 (`DAY == "01"` — Kickoff Mensal)
1. Criar um novo repositório **público** no GitHub (`AlessandroMoreira19`) para o projeto do mês atual conforme [`ROADMAP-2027.md`](./ROADMAP-2027.md), utilizando a ferramenta `create_github_repository` (`private: false`, `auto_init: true`) para que o repositório fique anexado aos recursos do projeto com acesso de push.
2. Inicializar a estrutura profissional em uma branch de kickoff com commits atômicos separados:
   - `chore:` estrutura base do projeto + `Dockerfile` / `docker-compose.yml`.
   - `ci:` configuração de linter + framework de testes com teste inicial real + pipeline de CI no GitHub Actions.
   - `docs:` `README.md` com visão arquitetural, diagramas Mermaid e instruções de uso.
3. Validar linter e testes localmente, fazer push da branch e abrir o Draft PR de kickoff.
4. Quebrar o projeto em **28 a 31 Issues técnicas reais** no GitHub seguindo o ciclo de 4 semanas:
   - **Semana 1:** Fundação, modelagem de dados e setup.
   - **Semana 2:** Core, algoritmos e regras de negócio.
   - **Semana 3:** Interface/CLI, integrações e casos de borda.
   - **Semana 4:** Testes de integração/E2E, observabilidade, otimização, deploy e documentação final.
5. Atualizar o [`ROADMAP-2027.md`](./ROADMAP-2027.md) no `portfolio-2027-hub` com o link do novo repositório e status `Em andamento` (via Draft PR com commits atômicos).

### FASE 2 — DEMAIS DIAS do Mês (Entrega Diária — 365 Dias sem Falhar)
1. Consultar o repositório ativo do mês no [`ROADMAP-2027.md`](./ROADMAP-2027.md).
2. **Verificação de Draft PR anterior aberto:** Se já existir um Draft PR aberto de um dia anterior aguardando revisão humana:
   - Executar o linter e os testes na branch desse PR para confirmar integridade.
   - Deixar um comentário objetivo de lembrete (`gh pr comment`) para revisão e merge.
   - Avançar para a próxima Issue independente criando uma nova branch a partir da `main` (caso a `main` ainda aguarde o merge do kickoff inicial, documentar explicitamente a ramificação base no corpo do PR).
3. Selecionar a próxima Issue aberta, implementar a solução completa seguindo a regra dos **3 commits atômicos** (`feat:`/`fix:`/`refactor:` + `test:` + `docs:`/`ci:`), validar linter + testes, fazer push na branch e abrir o Draft PR referenciando a Issue (`Closes #<numero>`).
4. **REGRA DOS DIAS EXTRAS:** Se todas as Issues do mês já tiverem sido concluídas antes do último dia do mês, executar uma entrega de polimento real por dia mantendo os 3 commits atômicos e Draft PR (ex: aumentar cobertura de testes, adicionar testes de carga/benchmark, enriquecer documentação técnica com diagramas Mermaid, auditar segurança/dependências ou preparar notas de release `v1.0.0`).
5. **REGRA DE CONTINGÊNCIA:** Se ocorrer algum bloqueio técnico intransponível no repositório do mês que impeça o build, documentar o diagnóstico completo em uma nova Issue técnica no repositório afetado e registrar o aprendizado/ADR (Architecture Decision Record) com validação automatizada no `portfolio-2027-hub` (em 3 commits atômicos + Draft PR) para garantir uma contribuição real de engenharia no dia.

### FASE 3 — ÚLTIMO DIA de Cada Mês (`TOMORROW_DAY == "01"` — Fechamento Mensal)
1. Atualizar o `README.md` do projeto do mês com instruções finais de uso, arquitetura consolidada e métricas de testes (em 3 commits atômicos + validação + Draft PR).
2. Atualizar o [`ROADMAP-2027.md`](./ROADMAP-2027.md) no `portfolio-2027-hub` marcando o mês como `Concluído` com resumo objetivo das entregas (via Draft PR com commits atômicos).

### FASE 4 — DIA `31/12/2027` (`TODAY == "2027-12-31"` — Encerramento do Ano)
1. Executar o fechamento de Dezembro (Fase 3) e gerar uma **retrospectiva técnica completa de 2027** no [`README.md`](./README.md) do `portfolio-2027-hub`, listando os 12 projetos construídos, links dos repositórios, stacks utilizadas, métricas de engenharia e principais aprendizados arquiteturais (via Draft PR com commits atômicos).
2. Encerrar o ciclo de 2027 notificando claramente que o objetivo dos **365 dias consecutivos de contribuições reais** foi concluído.

---

## Template Oficial de Draft Pull Request

```markdown
Closes #<numero-da-issue>

## O que foi feito
- Resumo direto das funcionalidades, testes e documentação entregues nos commits atômicos desta branch.

## Decisões técnicas
- Principais trade-offs de engenharia, padrões adotados, invariantes garantidas e motivos das escolhas técnicas (material de estudo para entrevistas).

## Como testar
1. Comandos exatos para rodar o linter.
2. Comandos exatos para rodar a suíte de testes unitários/integração e verificar os cenários cobertos.
```
