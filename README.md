# portfolio-2027-hub

Repositório central de governança, arquitetura e acompanhamento do **Roadmap de Portfólio de Engenharia de Software 2027** — **365 dias consecutivos** de contribuições reais (`01/01/2027` a `31/12/2027`) construindo **12 projetos de nível de produção** em Backend, Sistemas Distribuídos, Banco de Dados, Front-End, Mobile Offline-First, Tempo Real, IA/RAG, Segurança e DevOps/IaC.

## Documentos Principais

- **[`ROADMAP-2027.md`](./ROADMAP-2027.md):** Matriz anual dos 12 projetos, status em tempo real, escopo técnico detalhado por mês, histórico de fases e registro de contingências/ADRs.
- **[`AGENTS.md`](./AGENTS.md):** Regras globais inegociáveis (commits atômicos semânticos, Draft PRs estruturados, testes obrigatórios antes do push, identidade Git verificada) e protocolo diário das Fases `0` a `4`.

## Fluxo de Execução (365 Dias)

```mermaid
flowchart LR
    F0["Fase 0: Preparação Hub (Antes de 01/01/2027)"] --> F1["Fase 1: Kickoff Mensal (Dia 1 do Mês)"]
    F1 --> F2["Fase 2: Entrega Diária (3+ Commits Atômicos + Draft PR)"]
    F2 -->|"Próxima Issue / Polimento"| F2
    F2 --> F3["Fase 3: Fechamento Mensal (Último Dia do Mês)"]
    F3 -->|"Meses 01 a 11"| F1
    F3 -->|"31/12/2027"| F4["Fase 4: Retrospectiva Anual 2027"]
```

## Validação Local e Testes

Este hub possui validação automatizada em Python 3.12 (`stdlib`) e pipeline de CI no GitHub Actions para garantir a integridade do [`ROADMAP-2027.md`](./ROADMAP-2027.md), das regras em [`AGENTS.md`](./AGENTS.md) e dos links internos durante todas as atualizações de 2027:

```bash
# 1. Executar linter (Ruff)
ruff check scripts tests

# 2. Executar suíte de testes unitários e casos de borda
python3 -m unittest discover -s tests -v

# 3. Validar integridade estrutural do hub
python3 scripts/validate_hub.py
```
